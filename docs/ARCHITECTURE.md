# Architecture

## Clean architecture layers

```text
presentation/     FastAPI routes, DI, HTTP schemas
application/      use cases (TriageService)
domain/           entities, status enums
infrastructure/   SQLAlchemy models, session, repositories, seed
core/             settings, shared exceptions
```

Outbound adapters kept at app root for now: `crew.py` (LLM), `emailer.py`, `whatsapp.py`.

## Runtime flow

```text
Web UI / OpenAPI
      |
      v
presentation (TicketCreate validation)
      |
      v
TriageService
  1. StoreRepository.get_store
  2. PolicyRepository.get_default_policy
  3. TicketRepository.create (pending)
  4. crew.run_ticket(...)
  5. optional email / WhatsApp
  6. TicketRepository.mark_completed
      |
      v
SQLite (default) via SQLAlchemy ORM
```

## Persistence

| Table | Purpose |
|-------|---------|
| `stores` | Store master data |
| `assets` | Assets per store |
| `policies` | Maintenance SLA policy text |
| `maintenance_tickets` | Triage requests and agent results |

Default DB: `data/store_maintenance.db` (override with `DATABASE_URL`).
