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
