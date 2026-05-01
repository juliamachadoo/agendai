# AGENDai Fullstack Base

Base fullstack pronta para evolucao de produto com:
- Frontend: Next.js (App Router) + Tailwind
- Backend: FastAPI + Pydantic + SQLAlchemy
- Banco: PostgreSQL (Supabase via `DATABASE_URL`)
- Integracoes: n8n (webhook), LLM (OpenAI/Anthropic)
- Deploy: Docker + Docker Compose + Nginx (VPS-ready)

## Estrutura do projeto

```text
.
├── backend/
│   ├── app/
│   │   ├── core/          # config e settings
│   │   ├── db/            # engine, session e base
│   │   ├── integrations/  # calendar, n8n, llm
│   │   ├── models/        # modelos SQLAlchemy
│   │   ├── routers/       # endpoints FastAPI
│   │   ├── schemas/       # validacao com Pydantic
│   │   ├── services/      # regras de negocio
│   │   └── main.py
│   ├── requirements.txt
│   └── Dockerfile
├── frontend/
│   ├── app/               # Next.js app router
│   ├── lib/               # cliente HTTP para API
│   ├── tailwind.config.ts
│   ├── package.json
│   └── Dockerfile
├── nginx/
│   └── nginx.conf         # reverse proxy
├── docker-compose.yml
├── .env.example
└── DOCUMENTACAO_COMPLETA_AGENDAI_MVP.md
```

## Endpoints principais (backend)

- `GET /health`
- `POST /assistant/test`
- `GET /items`
- `POST /items`
- `GET /items/{item_id}`
- `PUT /items/{item_id}`
- `DELETE /items/{item_id}`
- `GET /webhooks/whatsapp`
- `POST /webhooks/whatsapp`
- `POST /calendar/google/connect`
- `GET /calendar/google/callback`

## Frontend de exemplo

A home (`frontend/app/page.tsx`) busca os itens da API e renderiza a lista, validando o fluxo de comunicacao frontend-backend.

## Como subir com Docker

1. Copie variaveis:
   - `cp .env.example .env`
2. Ajuste `DATABASE_URL` para seu Postgres/Supabase.
3. Suba os servicos:
   - `docker compose up --build`
4. Acesse:
   - App: [http://localhost](http://localhost)
   - API via proxy: [http://localhost/api/health](http://localhost/api/health)

## Observacoes de producao

- Nginx roteia:
  - `/` -> frontend
  - `/api/` -> backend
- Backend ja preparado para:
  - disparar webhook para n8n (`N8N_WEBHOOK_URL`)
  - habilitar providers LLM por env vars (`OPENAI_API_KEY`, `ANTHROPIC_API_KEY`)
- Base simples, modular e pronta para crescer sem refatoracao pesada.