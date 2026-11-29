# Architecture

## Overview

The app accepts a customer support ticket plus an order ID, runs four CrewAI agents in sequence, and returns a customer-ready reply. Optionally, FastAPI emails that reply over SMTP.

```text
Web UI (index.html)
        |
        v
FastAPI (app/main.py)
   |-- GET /          serve UI
   |-- GET /health    liveness
   |-- POST /triage   run crew (+ optional email)
        |
        v
run_ticket (app/crew.py)
   1. Ticket Triage Agent
   2. Order Investigator  --> order_lookup (app/tools.py)
   3. Resolution Policy   --> policy_lookup (app/tools.py)
   4. Customer Response Writer
        |
        v
LLM via Groq (app/llm.py) using LiteLLM under CrewAI
```

## Module responsibilities

| Module | Responsibility |
|--------|----------------|
| `app/main.py` | HTTP API, CORS, request validation, optional email after crew run |
| `app/crew.py` | Agent and task definitions; sequential Crew kickoff |
| `app/tools.py` | Mock order catalog and company policy tools |
| `app/llm.py` | Load `.env` and configure the CrewAI `LLM` |
| `app/emailer.py` | SMTP send using env credentials |
| `index.html` | Minimal browser UI for `/triage` |
| `Dockerfile` | Container image for uvicorn on port 8000 |

## Runtime flow

1. Client submits `order_id`, `ticket`, and optional `email`.
2. `run_ticket` builds four agents sharing one LLM config.
3. Tasks run sequentially; later tasks receive earlier task output as context.
4. Investigator and Policy agents call tools for facts and rules (not free-form invention of order rows).
5. Writer produces the final customer email text.
6. FastAPI returns `{ result, email_status }`. If `email` was set, `emailer.send_email` runs after the crew.

## Design choices

- **Sequential process** keeps triage → facts → policy → wording ordered and auditable.
- **Mock tools** make demos deterministic without a real OMS.
- **Secrets at the edge**: `.env` / runtime env only; never baked into the image (see `.dockerignore`).
- **CrewAI + LiteLLM**: Groq model IDs are routed through LiteLLM (`crewai[litellm]`).
