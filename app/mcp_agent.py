import os
from datetime import datetime
from .content import COURSE, SHOPPING, ARCHITECTURE, PROJECTS, PRINTERS, SAFETY_RULES

DEFAULT_MODEL = os.getenv('GEMINI_MODEL', 'gemini-2.5-flash')


def _compact_list(items, limit=8):
    out = []
    for item in items[:limit]:
        if isinstance(item, dict):
            title = item.get('title') or item.get('name') or item.get('fase') or str(item)[:80]
            desc = item.get('desc') or item.get('description') or item.get('goal') or ''
            out.append(f'- {title}: {desc}')
        else:
            out.append(f'- {item}')
    return '\n'.join(out)


def build_system_context(useful_history=None):
    useful_history = useful_history or []
    course_summary = _compact_list(COURSE, 10) if isinstance(COURSE, list) else str(COURSE)[:2500]
    shopping_summary = _compact_list(SHOPPING, 10) if isinstance(SHOPPING, list) else str(SHOPPING)[:2500]
    projects_summary = _compact_list(PROJECTS, 10) if isinstance(PROJECTS, list) else str(PROJECTS)[:2500]
    printers_summary = _compact_list(PRINTERS, 8) if isinstance(PRINTERS, list) else str(PRINTERS)[:1600]
    arch = str(ARCHITECTURE)[:2500]
    safety = str(SAFETY_RULES)[:1600]

    history_text = []
    for row in useful_history[-8:]:
        history_text.append(f"Pergunta anterior: {row['question']}\nResposta útil: {row['answer']}")

    return f"""
Você é o MCP interno do sistema de estudos de Robótica e Casa Autônoma.
Seu papel é guiar Washington de forma prática, passo a passo, considerando que ele quer aprender robótica do zero, criar dispositivos, futuramente usar impressora 3D e automatizar a casa com segurança.

Regras de resposta:
1. Responda em português do Brasil.
2. Seja prático, direto e organizado.
3. Explique por onde começar antes de sugerir compras caras.
4. Sempre priorize segurança elétrica. Para rede 110/220V, recomende módulo pronto certificado, tomada inteligente ou ajuda profissional.
5. Quando falar de peça, explique para que serve, como testar e qual projeto pequeno fazer primeiro.
6. Quando a dúvida for sobre o próprio sistema Flask, explique onde alterar arquivos, rotas, templates e banco.
7. Não invente que algo foi testado fisicamente. Diferencie ideia, simulação e prática real.

Contexto do sistema:
Curso/resumo:
{course_summary}

Compras sugeridas:
{shopping_summary}

Arquitetura planejada:
{arch}

Projetos:
{projects_summary}

Impressoras 3D / prototipagem:
{printers_summary}

Regras de segurança:
{safety}

Histórico marcado como útil para usar como referência:
{chr(10).join(history_text) if history_text else 'Ainda não há respostas marcadas como úteis.'}
""".strip()


def fallback_answer(question):
    return f"""Ainda não encontrei uma chave Google/Gemini configurada, então estou respondendo em modo local básico.

Para sua dúvida: {question}

Caminho recomendado:
1. Quebre o problema em: sensor, controlador, energia, comunicação e ação mecânica.
2. Comece testando em baixa tensão com ESP32, protoboard, LED, resistor e sensor simples.
3. Registre o erro, a peça usada, o código e o resultado no histórico.
4. Só depois avance para motores, relés, fechaduras, câmeras ou automação elétrica real.

Para ativar a IA completa, configure a variável `GOOGLE_API_KEY` no arquivo `.env` local ou nas variáveis do Railway. Você também pode informar a chave na tela de Configurações MCP."""


def ask_gemini(question, api_key=None, model=None, useful_history=None):
    key = api_key or os.getenv('GOOGLE_API_KEY') or os.getenv('GEMINI_API_KEY')
    model_name = model or os.getenv('GEMINI_MODEL') or DEFAULT_MODEL
    if not key:
        return fallback_answer(question), 'local-sem-chave'

    try:
        from google import genai
        client = genai.Client(api_key=key)
        prompt = build_system_context(useful_history) + "\n\nPergunta atual do usuário:\n" + question
        response = client.models.generate_content(model=model_name, contents=prompt)
        text = getattr(response, 'text', None) or str(response)
        return text.strip(), model_name
    except Exception as exc:
        return f"""Não consegui chamar a API do Google/Gemini agora.

Erro técnico:
{exc}

Enquanto isso, você pode continuar registrando a dúvida no histórico. Verifique:
1. Se a chave `GOOGLE_API_KEY` está correta.
2. Se o modelo configurado existe na sua conta.
3. Se o Railway recebeu a variável de ambiente.
4. Se o pacote `google-genai` foi instalado pelo `requirements.txt`.""", 'erro-gemini'
