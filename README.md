# 🧠 AGENDai — Assistente Pessoal de Agenda via WhatsApp
## MVP – README Técnico

O AGENDai é um assistente pessoal inteligente que permite ao usuário gerenciar sua agenda pelo WhatsApp, usando linguagem natural.
O foco deste MVP é simples, direto e funcional: um único usuário, uma agenda, um WhatsApp.

## 📚 Documentação Completa
A documentação hiper detalhada do MVP está em:
- `DOCUMENTACAO_COMPLETA_AGENDAI_MVP.md`

## 🎯 Objetivo do MVP
Validar se um assistente conversacional pode:
- Entender mensagens como
    - “reunião terça às 15”
- Identificar título, data, hora e duração
- Detectar conflitos automaticamente
- Confirmar antes de criar eventos
- Salvar compromissos no banco (Supabase)
- Criar eventos no Google Calendar
- Responder com mensagens claras no WhatsApp
- Enviar lembretes automáticos antes dos compromissos
- Se o endpoint ```POST /assistant/test``` retornar corretamente:
    - a intenção
    - dados extraídos
    - campos faltantes
    - próximo passo
👉 Seu core está validado.

## 🏗️ Stack do Projeto (Simples e Escalável)

| Camada | Tecnologia | 
| :---: | :---: | 
| IDE| VSCode |
| Código| GitHub |
| Backend | FastAPI (Railway) |
| Banco | Supabase (PostgreSQL) |
| Frontend | Next.js (Vercel) |
| LLM | Integração local |
| WhatsApp | Cloud API |
| Calendar | Google Calendar API | 

Essa stack é madura, enxuta e totalmente padrão em startups modernas.

## 📁 Estrutura do Projeto
```
agendai/
  apps/
    api/
      main.py
      config.py
      db.py
      models/
      routers/
      services/
      assistant/
        intent_router.py
        entity_extractor.py
        pending_action_manager.py
        conflict_checker.py
        slot_suggester.py
        decision_engine.py
        response_builder.py
        pipeline.py
    web/
  packages/
    ui/
    types/
  README.md
  requirements.txt
  .env
  ```
  
## ⚙️ Como Rodar Localmente (Backend)

### 1. Criar ambiente virtual
```
python -m venv .venv
```

### 2. Ativar ambiente
#### Windows
```python
.venv\Scripts\activate
```
#### Mac/Linux
````python
source venv/bin/activate
````

### 3. Instalar dependências
```python
pip install fastapi uvicorn sqlalchemy alembic pydantic-settings python-dotenv psycopg2
```

### 4. Rodar servidor
```python 
uvicorn apps.api.main:app --reload
```

Acesse:
👉 http://127.0.0.1:8000/health

## 🤖 Assistente — Pipeline
Pipeline completo para entender mensagens:
1. Detectar intenção
2. Extrair entidades
3. Validar campos
4. Manter estado conversacional (pending actions)
5. Verificar conflitos
6. Perguntar informações faltantes
7. Confirmar
8. Criar evento
9. Responder no WhatsApp

## 🔌 Integrações
### WhatsApp
- Recebe mensagens (Webhook)
- Chama o assistente
- Envia resposta via Cloud API

### Google Calendar
- OAuth
- Criação de eventos
- Fallback automático para calendário backup (futuro)

## ⏰ Lembretes (MVP)
Quando um compromisso é criado:
- Calcula trigger (ex: 10 min antes)
- Salva em reminders
- Um scheduler roda a cada minuto
- Envia mensagem no WhatsApp

## 🛣️ Roadmap Técnico
### Fase 1
Backend + models + CRUD

### Fase 2
Assistant pipeline + /assistant/test

### Fase 3
Google Calendar

### Fase 4
WhatsApp Webhook

### Fase 5
Lembretes via WhatsApp

### Fase 6
Frontend simples (Vercel)

## ✔️ MVP Concluído Quando:
- Cria compromissos via texto
- Consulta agenda
- Detecta conflitos
- Confirma antes de salvar
- Salva no Supabase
- Cria no Google Calendar
- Responde no WhatsApp
- Envia lembretes automáticos

### 💬 Observação Final
O AGENDai nasce como:<br>
👉 um assistente pessoal via WhatsApp <br>

E evolui para:<br>
👉 uma plataforma completa de agendamento inteligente.