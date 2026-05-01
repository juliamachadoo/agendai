# AGENDai - Documentacao Completa do Projeto (MVP)

## 1) O que e o AGENDai

O AGENDai e um sistema inteligente de gestao de agenda com interface principal no WhatsApp.
O usuario conversa em linguagem natural, e o backend interpreta a intencao, coleta dados faltantes, cria eventos reais no Google Calendar, responde com clareza e envia lembretes automaticos.

Capacidades centrais do produto:
- criar compromissos;
- consultar agenda;
- cancelar eventos;
- sugerir horarios alternativos;
- detectar conflitos;
- enviar lembretes;
- manter contexto conversacional entre mensagens.

Principio de UX do MVP:
> Sem formularios e sem painel obrigatorio. Toda interacao acontece por conversa.

---

## 2) Objetivo do MVP

Objetivo pratico:
> Validar que pessoas conseguem e querem gerenciar compromissos pelo WhatsApp como interface unica, com execucao real no calendario.

O MVP precisa comprovar:
- compreensao de linguagem natural;
- interpretacao de intencao com dados estruturados;
- criacao/cancelamento/consulta de agenda com seguranca;
- funcionamento ponta a ponta entre WhatsApp, backend, banco e Google Calendar.

Sinal tecnico minimo de validacao:
- endpoint `POST /assistant/test` retornando:
  - intencao;
  - dados extraidos;
  - campos faltantes;
  - acao recomendada.

---

## 3) Arquitetura do Sistema (Backend)

Backend em FastAPI, com arquitetura modular e responsabilidades separadas.

Estrutura principal:

```text
apps/api/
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
    slot_suggester.py
    conflict_checker.py
    decision_engine.py
    response_builder.py
    pipeline.py
```

Interpretacao arquitetural:
- `routers/`: camada HTTP (webhooks e APIs do MVP);
- `services/`: integracoes externas e logica de infraestrutura;
- `models/`: representacao de persistencia;
- `assistant/`: cerebro conversacional, isolado e testavel;
- `config.py` e `db.py`: bootstrap, variaveis e conexoes.

---

## 4) O Cerebro do Sistema: Assistant Pipeline

O pipeline e o nucleo do AGENDai.

Fluxo logico:

```text
mensagem
-> detect_intent
-> extract_entities
-> check_pending_action
-> merge_context
-> validate_fields
-> conflict_checker
-> decision_engine
-> response_builder
-> mensagem final de WhatsApp
```

### 4.1 Modulos e responsabilidades

#### `intent_router.py`
Identifica o que o usuario quer fazer.
Exemplos:
- "marcar reuniao"
- "o que tenho hoje?"
- "cancela reuniao"

Saida esperada:
- `intent` (ex.: `create_appointment`, `query_schedule`, `cancel_appointment`)
- `confidence` (quando aplicavel)

#### `entity_extractor.py`
Extrai entidades da mensagem:
- titulo;
- data;
- hora;
- duracao.

Saida esperada:
- objeto estruturado com entidades normalizadas.

#### `pending_action_manager.py`
Gerencia o estado conversacional:
- identifica se falta informacao;
- persiste contexto parcial;
- retoma conversa do ponto certo na mensagem seguinte.

Responsavel por estados como:
- aguardando horario;
- aguardando duracao;
- aguardando confirmacao.

#### `slot_suggester.py`
Quando ha conflito, sugere horarios alternativos validos.
Estrategia simples de MVP:
- procurar slots proximos (ex.: +30, +60, +90 min);
- respeitar janela de horario util configurada.

#### `conflict_checker.py`
Compara evento solicitado com eventos existentes para detectar sobreposicao.

Regra base de sobreposicao:
- `novo_inicio < evento_existente_fim`
- `novo_fim > evento_existente_inicio`

#### `decision_engine.py`
Decide a proxima acao:
- perguntar algo?
- confirmar dados?
- criar evento?
- negar por conflito?
- apresentar sugestoes?

#### `response_builder.py`
Gera a resposta final:
- curta;
- clara;
- profissional;
- estilo WhatsApp.

#### `pipeline.py`
Orquestra todos os modulos em ordem, garantindo:
- consistencia de contexto;
- observabilidade;
- previsibilidade do fluxo.

---

## 5) Models (Banco de Dados no Supabase/Postgres)

Tabelas base do MVP e campos nucleares.

### 5.1 `users`
- `id`
- `phone_number`
- `name` (opcional)
- `created_at`

### 5.2 `appointments`
- `id`
- `user_id`
- `title`
- `start_datetime`
- `end_datetime`
- `created_at`

### 5.3 `pending_actions`
- `id`
- `user_id`
- `context_type` (ex.: `waiting_duration`)
- `data` (JSON)
- `created_at`

### 5.4 `messages`
- `id`
- `user_id`
- `direction` (`in` / `out`)
- `message`
- `created_at`

### 5.5 `reminders`
- `id`
- `appointment_id`
- `trigger_at`
- `status`
- `sent_at`

### 5.6 `calendar_connections`
- `id`
- `user_id`
- `google_access_token`
- `google_refresh_token`
- `token_expiration`

### 5.7 Campos extras recomendados (opcional, sem quebrar MVP)
- `users.timezone`
- `appointments.status`
- `appointments.google_event_id`
- `pending_actions.expires_at`
- `messages.payload_json`
- `reminders.attempt_count`

---

## 6) Integracao Google Calendar

Criar camada de abstracao por provedor para manter arquitetura limpa.

Exemplo de contrato:

```python
class CalendarProvider:
    def create_event(self, user, event): ...
    def list_events(self, user, start, end): ...
    def delete_event(self, user, event_id): ...
```

Factory de resolucao:
- `build_provider(connection)`

No MVP:
- Google como primeiro provedor.

Capacidades obrigatorias da integracao:
- OAuth;
- refresh token automatico;
- criacao de eventos;
- listagem de eventos para consulta e conflito;
- cancelamento/exclusao de evento.

---

## 7) Integracao WhatsApp Cloud API (Meta)

### 7.1 Setup minimo
1. Criar app no Meta Developers.
2. Adicionar produto WhatsApp.
3. Obter credenciais:
   - `WHATSAPP_PHONE_ID`
   - `WHATSAPP_WABA_ID`
   - `WHATSAPP_TOKEN`
   - `WHATSAPP_VERIFY_TOKEN`

### 7.2 Endpoints de webhook
- `GET /webhooks/whatsapp` (verificacao inicial do webhook)
- `POST /webhooks/whatsapp` (recebimento de mensagens/eventos)

### 7.3 Fluxo operacional
1. WhatsApp envia evento para o webhook.
2. Backend recebe e normaliza.
3. Pipeline processa mensagem.
4. Backend envia resposta via API do WhatsApp.
5. Usuario recebe retorno no chat.

Boas praticas:
- idempotencia por `message_id`;
- logs estruturados;
- tratamento de retries.

---

## 8) Sistema de Lembretes Automaticos

Fluxo MVP:
1. Ao criar evento, gerar registro em `reminders`.
2. Cron job (Railway) roda a cada minuto.
3. Buscar lembretes pendentes.
4. Se `trigger_at <= agora`, enviar mensagem no WhatsApp.
5. Marcar como enviado (`status = sent`, `sent_at = now()`).

Tratamento de erro recomendado:
- atualizar `status = failed` quando necessario;
- registrar causa da falha para rastreabilidade;
- implementar retries controlados em evolucao posterior.

---

## 9) Endpoints do MVP

### 9.1 Core
- `GET /health`
- `POST /assistant/test`

### 9.2 Agenda
- `POST /appointments`
- `GET /schedule/day`
- `GET /schedule/week`
- `GET /schedule/month`

### 9.3 WhatsApp
- `GET /webhooks/whatsapp`
- `POST /webhooks/whatsapp`

### 9.4 Google
- `POST /calendar/google/connect`
- `GET /calendar/google/callback`

### 9.5 Contrato esperado de `POST /assistant/test`
Retornar no minimo:
- `intent`
- `extracted_data` (ou `entities`)
- `missing_fields`
- `recommended_action`

Exemplo:
```json
{
  "intent": "create_appointment",
  "extracted_data": {
    "title": "Reuniao",
    "date": "2026-05-02",
    "time": "14:00",
    "duration_minutes": 60
  },
  "missing_fields": [],
  "recommended_action": "confirm_create"
}
```

---

## 10) Ordem de Implementacao (Certa)

### Fase 1 - Infra
- venv;
- requirements;
- estrutura de pastas;
- README;
- `config.py`;
- conexao com Supabase;
- `test_setting.py`.

### Fase 2 - Banco
- models;
- `alembic init`;
- migrations;
- apply migrations.

### Fase 3 - Assistente
- pipeline;
- intent detection;
- entity extractor;
- pending action;
- conflict checker;
- decision engine;
- response builder;
- `POST /assistant/test` funcional.

### Fase 4 - Google Calendar
- OAuth;
- criacao de eventos.

### Fase 5 - WhatsApp
- webhook;
- envio de mensagens;
- integracao com pipeline.

### Fase 6 - Lembretes
- criacao de reminders;
- cron job;
- envio automatizado.

### Fase 7 - UI minimal (opcional no MVP)
- interface simples de apoio operacional/visualizacao.

---

## 11) Criterios de Aceite do MVP

O MVP e considerado concluido quando:
- usuario cria compromisso por mensagem natural;
- usuario consulta agenda por dia/semana/mes;
- usuario cancela compromisso com seguranca;
- conflitos sao detectados e alternativas sao sugeridas;
- evento e refletido no Google Calendar;
- lembrete automatico e enviado no horario esperado;
- endpoint `POST /assistant/test` responde com estrutura correta.

---

## 12) Requisitos Nao Funcionais

- **Confiabilidade:** nao perder eventos de entrada do WhatsApp.
- **Rastreabilidade:** logar cada etapa do pipeline com correlacao por usuario/mensagem.
- **Seguranca:** tokens e secrets fora do codigo, em variaveis de ambiente.
- **Escalabilidade inicial:** arquitetura modular para evoluir sem reescrever o core.
- **Manutenibilidade:** modulos pequenos, testaveis e com responsabilidade unica.

---

## 13) Variaveis de Ambiente (Base MVP)

- `APP_ENV`
- `DATABASE_URL`
- `SUPABASE_URL`
- `SUPABASE_SERVICE_KEY`
- `WHATSAPP_PHONE_ID`
- `WHATSAPP_WABA_ID`
- `WHATSAPP_TOKEN`
- `WHATSAPP_VERIFY_TOKEN`
- `GOOGLE_CLIENT_ID`
- `GOOGLE_CLIENT_SECRET`
- `GOOGLE_REDIRECT_URI`
- `LOG_LEVEL`

---

## 14) Roadmap Pos-MVP

- recorrencia de eventos;
- multiusuario com perfis;
- painel web com visao da agenda;
- sugestoes proativas com IA;
- integracoes adicionais de calendario/canais.

---

## 15) Definicao Final de Sucesso

Se o usuario consegue, por WhatsApp:
- pedir compromissos em linguagem natural;
- receber perguntas somente quando necessario;
- concluir criacao/consulta/cancelamento com confianca;
- receber lembretes no momento correto;

entao o AGENDai validou seu MVP com sucesso.
