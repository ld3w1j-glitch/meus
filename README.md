# Robótica e Casa Autônoma - Flask + MCP Google/Gemini

Site de estudos para aprender robótica do zero, planejar automação residencial, organizar compras, registrar progresso e conversar com um MCP interno usando a API do Google/Gemini.

## Rodar no Windows

```bat
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python run.py
```

Abra: `http://127.0.0.1:5000`

## MCP / Chat IA

Acesse o menu **MCP / Chat IA**.

O MCP conhece:

- roteiro do curso;
- lista de compras;
- arquitetura da casa autônoma;
- projetos práticos;
- impressão 3D;
- regras de segurança;
- histórico marcado como útil.

Se uma resposta não ajudar, clique em **Não usar como base** ou **Remover**. Assim ela deixa de alimentar as próximas respostas.

## Configurar Google/Gemini localmente

Crie um arquivo `.env` baseado no `.env.example`:

```env
GOOGLE_API_KEY=sua_chave_aqui
GEMINI_MODEL=gemini-2.5-flash
```

Também é possível salvar a chave pela página MCP, mas para produção é mais seguro usar variável de ambiente.

## Preparado para Railway

Arquivos incluídos:

- `requirements.txt`
- `Procfile`
- `railway.json`
- `runtime.txt`

No Railway, configure as variáveis:

```env
GOOGLE_API_KEY=sua_chave_google_ai_studio
GEMINI_MODEL=gemini-2.5-flash
SECRET_KEY=uma_chave_segura
```

Start command:

```bash
gunicorn run:app --bind 0.0.0.0:$PORT
```

## Observação sobre SQLite no Railway

O histórico usa SQLite em `data/progresso.sqlite3`. Funciona para teste, mas em deploy na nuvem o disco pode ser temporário dependendo da configuração. Para uso sério, o próximo passo é trocar para PostgreSQL no Railway.
