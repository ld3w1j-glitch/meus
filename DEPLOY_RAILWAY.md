# Subir no Railway

## 1. Enviar para GitHub

Crie um repositório e envie todos os arquivos deste projeto, exceto `venv/` e `.env`.

## 2. Criar projeto no Railway

1. Railway > New Project.
2. Deploy from GitHub Repo.
3. Selecione o repositório.
4. Railway detecta Python pelo `requirements.txt`.

## 3. Variáveis de ambiente

No serviço do Railway, vá em Variables e adicione:

```env
GOOGLE_API_KEY=sua_chave_google_ai_studio
GEMINI_MODEL=gemini-2.5-flash
SECRET_KEY=crie-uma-chave-grande-e-segura
```

## 4. Start command

O projeto já tem `Procfile` e `railway.json`, mas se precisar configurar manualmente use:

```bash
gunicorn run:app --bind 0.0.0.0:$PORT
```

## 5. Banco de dados

SQLite está pronto para testes. Para produção de verdade, adicione PostgreSQL no Railway e depois migre o histórico MCP para ele.
