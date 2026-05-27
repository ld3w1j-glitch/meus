from flask import Blueprint, render_template, request, redirect, url_for, jsonify
from .content import COURSE, SHOPPING, ARCHITECTURE, PROJECTS, PRINTERS, SAFETY_RULES
from .db import get_conn
from .mcp_agent import ask_gemini

bp = Blueprint('main', __name__)

CHECKLIST = [
    ('setup_pc', 'Instalar Python, VS Code, Arduino IDE e Thonny'),
    ('multimetro', 'Comprar e aprender a usar multímetro'),
    ('led', 'Fazer primeiro LED com resistor'),
    ('esp32_web', 'Criar primeira página web no ESP32'),
    ('mqtt', 'Instalar broker MQTT e enviar leitura de sensor'),
    ('flask_dashboard', 'Criar dashboard Flask da casa'),
    ('home_assistant', 'Instalar Home Assistant em servidor local'),
    ('first_3d_part', 'Modelar e imprimir primeira caixa para ESP32'),
    ('safety_review', 'Criar regras de segurança antes de automatizar energia real'),
]


def ensure_mcp_tables(conn):
    conn.execute("""
        CREATE TABLE IF NOT EXISTS mcp_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            question TEXT NOT NULL,
            answer TEXT NOT NULL,
            model TEXT,
            useful INTEGER NOT NULL DEFAULT 1,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS settings (
            key TEXT PRIMARY KEY,
            value TEXT NOT NULL,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()


@bp.route('/')
def portal():
    return render_template('portal.html')


@bp.route('/robotica-casa')
def index():
    return render_template('index.html', course=COURSE, projects=PROJECTS[:4], architecture=ARCHITECTURE)


@bp.route('/curso')
def curso():
    return render_template('curso.html', course=COURSE)


@bp.route('/compras')
def compras():
    return render_template('compras.html', shopping=SHOPPING, printers=PRINTERS)


@bp.route('/arquitetura')
def arquitetura():
    return render_template('arquitetura.html', architecture=ARCHITECTURE, safety=SAFETY_RULES)


@bp.route('/projetos')
def projetos():
    return render_template('projetos.html', projects=PROJECTS)


@bp.route('/impressao-3d')
def impressao_3d():
    return render_template('impressao_3d.html', printers=PRINTERS)


@bp.route('/progresso', methods=['GET', 'POST'])
def progresso():
    with get_conn() as conn:
        for cid, title in CHECKLIST:
            conn.execute('INSERT OR IGNORE INTO checklist(id, title, done) VALUES (?, ?, 0)', (cid, title))
        conn.commit()
        if request.method == 'POST':
            title = request.form.get('title', '').strip()
            body = request.form.get('body', '').strip()
            if title and body:
                conn.execute('INSERT INTO notes(title, body) VALUES (?, ?)', (title, body))
                conn.commit()
            return redirect(url_for('main.progresso'))
        rows = conn.execute('SELECT * FROM checklist ORDER BY id').fetchall()
        notes = conn.execute('SELECT * FROM notes ORDER BY created_at DESC').fetchall()
    return render_template('progresso.html', checklist=rows, notes=notes)


@bp.route('/api/checklist/<item_id>', methods=['POST'])
def toggle_checklist(item_id):
    data = request.get_json(silent=True) or {}
    done = 1 if data.get('done') else 0
    with get_conn() as conn:
        conn.execute('UPDATE checklist SET done=?, updated_at=CURRENT_TIMESTAMP WHERE id=?', (done, item_id))
        conn.commit()
    return jsonify({'ok': True, 'id': item_id, 'done': done})


@bp.route('/mcp', methods=['GET', 'POST'])
def mcp():
    with get_conn() as conn:
        ensure_mcp_tables(conn)
        if request.method == 'POST':
            question = request.form.get('question', '').strip()
            if question:
                settings = {r['key']: r['value'] for r in conn.execute('SELECT key, value FROM settings').fetchall()}
                useful_history = conn.execute('SELECT * FROM mcp_history WHERE useful=1 ORDER BY created_at DESC LIMIT 8').fetchall()
                answer, model = ask_gemini(
                    question,
                    api_key=settings.get('google_api_key'),
                    model=settings.get('gemini_model') or None,
                    useful_history=useful_history,
                )
                conn.execute('INSERT INTO mcp_history(question, answer, model, useful) VALUES (?, ?, ?, 1)', (question, answer, model))
                conn.commit()
            return redirect(url_for('main.mcp'))

        history = conn.execute('SELECT * FROM mcp_history ORDER BY created_at DESC LIMIT 50').fetchall()
        settings = {r['key']: r['value'] for r in conn.execute('SELECT key, value FROM settings').fetchall()}
    return render_template('mcp.html', history=history, settings=settings)


@bp.route('/mcp/config', methods=['POST'])
def mcp_config():
    google_api_key = request.form.get('google_api_key', '').strip()
    gemini_model = request.form.get('gemini_model', '').strip() or 'gemini-2.5-flash'
    with get_conn() as conn:
        ensure_mcp_tables(conn)
        if google_api_key:
            conn.execute('INSERT OR REPLACE INTO settings(key, value, updated_at) VALUES (?, ?, CURRENT_TIMESTAMP)', ('google_api_key', google_api_key))
        conn.execute('INSERT OR REPLACE INTO settings(key, value, updated_at) VALUES (?, ?, CURRENT_TIMESTAMP)', ('gemini_model', gemini_model))
        conn.commit()
    return redirect(url_for('main.mcp'))


@bp.route('/mcp/history/<int:item_id>/delete', methods=['POST'])
def mcp_delete(item_id):
    with get_conn() as conn:
        ensure_mcp_tables(conn)
        conn.execute('DELETE FROM mcp_history WHERE id=?', (item_id,))
        conn.commit()
    return redirect(url_for('main.mcp'))


@bp.route('/mcp/history/<int:item_id>/toggle-useful', methods=['POST'])
def mcp_toggle_useful(item_id):
    with get_conn() as conn:
        ensure_mcp_tables(conn)
        row = conn.execute('SELECT useful FROM mcp_history WHERE id=?', (item_id,)).fetchone()
        if row:
            new_value = 0 if row['useful'] else 1
            conn.execute('UPDATE mcp_history SET useful=? WHERE id=?', (new_value, item_id))
            conn.commit()
    return redirect(url_for('main.mcp'))

DEFAULT_EDITOR_HTML = """<section class="hero-editor">
  <h1>Meu primeiro projeto visual</h1>
  <p>Edite o HTML, CSS e JavaScript nos campos ao lado. A prévia atualiza automaticamente.</p>
  <button onclick="mostrarMensagem()">Testar JavaScript</button>
</section>
<section class="cards-demo">
  <article><strong>Sensor</strong><span>ESP32 + DHT22</span></article>
  <article><strong>Ação</strong><span>Relé seguro / servo / motor</span></article>
  <article><strong>Painel</strong><span>Flask + SQLite + IA</span></article>
</section>"""

DEFAULT_EDITOR_CSS = """body{font-family:Arial,sans-serif;margin:0;padding:30px;background:#101827;color:#f8fafc}.hero-editor{padding:30px;border-radius:22px;background:linear-gradient(135deg,#2563eb,#14b8a6)}button{border:0;border-radius:12px;padding:12px 16px;font-weight:700;cursor:pointer}.cards-demo{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin-top:18px}article{background:rgba(255,255,255,.10);border:1px solid rgba(255,255,255,.18);padding:18px;border-radius:18px}article span{display:block;color:#cbd5e1;margin-top:6px}@media(max-width:700px){.cards-demo{grid-template-columns:1fr}}"""

DEFAULT_EDITOR_JS = """function mostrarMensagem(){
  alert('Seu editor Flask está funcionando!');
}"""


def _ensure_editor_tables(conn):
    ensure_mcp_tables(conn)
    conn.execute('''
        CREATE TABLE IF NOT EXISTS editor_projects (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            html TEXT NOT NULL,
            css TEXT NOT NULL,
            js TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.execute('''
        CREATE TABLE IF NOT EXISTS editor_ai_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            project_id INTEGER,
            request TEXT NOT NULL,
            answer TEXT NOT NULL,
            model TEXT,
            useful INTEGER NOT NULL DEFAULT 1,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()


def _get_or_create_editor_project(conn, project_id=None):
    _ensure_editor_tables(conn)
    row = None
    if project_id:
        row = conn.execute('SELECT * FROM editor_projects WHERE id=?', (project_id,)).fetchone()
    if row:
        return row
    row = conn.execute('SELECT * FROM editor_projects ORDER BY updated_at DESC, id DESC LIMIT 1').fetchone()
    if row:
        return row
    cur = conn.execute(
        'INSERT INTO editor_projects(name, html, css, js) VALUES (?, ?, ?, ?)',
        ('Projeto inicial', DEFAULT_EDITOR_HTML, DEFAULT_EDITOR_CSS, DEFAULT_EDITOR_JS),
    )
    conn.commit()
    return conn.execute('SELECT * FROM editor_projects WHERE id=?', (cur.lastrowid,)).fetchone()


@bp.route('/editor')
def editor_home():
    selected_id = request.args.get('project_id', type=int)
    with get_conn() as conn:
        project = _get_or_create_editor_project(conn, selected_id)
        projects = conn.execute('SELECT id, name, updated_at FROM editor_projects ORDER BY updated_at DESC, id DESC').fetchall()
        history = conn.execute('SELECT * FROM editor_ai_history ORDER BY created_at DESC LIMIT 25').fetchall()
        settings = {r['key']: r['value'] for r in conn.execute('SELECT key, value FROM settings').fetchall()}
    return render_template('editor.html', project=project, projects=projects, history=history, settings=settings)


@bp.route('/editor/save', methods=['POST'])
def editor_save():
    project_id = request.form.get('project_id', type=int)
    name = request.form.get('name', '').strip() or 'Projeto sem nome'
    html = request.form.get('html', '')
    css = request.form.get('css', '')
    js = request.form.get('js', '')
    with get_conn() as conn:
        _ensure_editor_tables(conn)
        if project_id:
            conn.execute('UPDATE editor_projects SET name=?, html=?, css=?, js=?, updated_at=CURRENT_TIMESTAMP WHERE id=?', (name, html, css, js, project_id))
            conn.commit()
            new_id = project_id
        else:
            cur = conn.execute('INSERT INTO editor_projects(name, html, css, js) VALUES (?, ?, ?, ?)', (name, html, css, js))
            conn.commit()
            new_id = cur.lastrowid
    return redirect(url_for('main.editor_home', project_id=new_id))


@bp.route('/editor/new', methods=['POST'])
def editor_new():
    with get_conn() as conn:
        _ensure_editor_tables(conn)
        cur = conn.execute('INSERT INTO editor_projects(name, html, css, js) VALUES (?, ?, ?, ?)', ('Novo projeto', DEFAULT_EDITOR_HTML, DEFAULT_EDITOR_CSS, DEFAULT_EDITOR_JS))
        conn.commit()
    return redirect(url_for('main.editor_home', project_id=cur.lastrowid))


@bp.route('/editor/delete/<int:project_id>', methods=['POST'])
def editor_delete(project_id):
    with get_conn() as conn:
        _ensure_editor_tables(conn)
        conn.execute('DELETE FROM editor_projects WHERE id=?', (project_id,))
        conn.execute('DELETE FROM editor_ai_history WHERE project_id=?', (project_id,))
        conn.commit()
    return redirect(url_for('main.editor_home'))


@bp.route('/editor/ai', methods=['POST'])
def editor_ai():
    project_id = request.form.get('project_id', type=int)
    request_text = request.form.get('request', '').strip()
    html = request.form.get('html', '')
    css = request.form.get('css', '')
    js = request.form.get('js', '')
    if not request_text:
        return redirect(url_for('main.editor_home', project_id=project_id))
    with get_conn() as conn:
        _ensure_editor_tables(conn)
        settings = {r['key']: r['value'] for r in conn.execute('SELECT key, value FROM settings').fetchall()}
        useful_history = conn.execute('SELECT * FROM mcp_history WHERE useful=1 ORDER BY created_at DESC LIMIT 6').fetchall()
        prompt = f"""
Você está dentro do Editor do sistema Flask de Robótica e Casa Autônoma.
O usuário quer modificar um projeto web com HTML, CSS e JavaScript separados.
Responda em português, de forma prática.
Quando sugerir código, separe claramente em blocos: HTML, CSS e JS.
Não remova funcionalidades sem explicar.

Pedido do usuário:
{request_text}

HTML atual:
{html[:8000]}

CSS atual:
{css[:8000]}

JS atual:
{js[:8000]}
""".strip()
        answer, model = ask_gemini(prompt, api_key=settings.get('google_api_key'), model=settings.get('gemini_model') or None, useful_history=useful_history)
        conn.execute('INSERT INTO editor_ai_history(project_id, request, answer, model, useful) VALUES (?, ?, ?, ?, 1)', (project_id, request_text, answer, model))
        conn.commit()
    return redirect(url_for('main.editor_home', project_id=project_id))


@bp.route('/editor/history/<int:item_id>/delete', methods=['POST'])
def editor_history_delete(item_id):
    project_id = request.form.get('project_id', type=int)
    with get_conn() as conn:
        _ensure_editor_tables(conn)
        conn.execute('DELETE FROM editor_ai_history WHERE id=?', (item_id,))
        conn.commit()
    return redirect(url_for('main.editor_home', project_id=project_id))


@bp.route('/editor/history/<int:item_id>/toggle-useful', methods=['POST'])
def editor_history_toggle_useful(item_id):
    project_id = request.form.get('project_id', type=int)
    with get_conn() as conn:
        _ensure_editor_tables(conn)
        row = conn.execute('SELECT useful FROM editor_ai_history WHERE id=?', (item_id,)).fetchone()
        if row:
            conn.execute('UPDATE editor_ai_history SET useful=? WHERE id=?', (0 if row['useful'] else 1, item_id))
            conn.commit()
    return redirect(url_for('main.editor_home', project_id=project_id))
