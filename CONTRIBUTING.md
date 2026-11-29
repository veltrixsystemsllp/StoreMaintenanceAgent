# Contributing

Thanks for your interest in improving the CrewAI Order Ticket Resolution Agent.

## Development setup

1. Use Python 3.10–3.13.
2. Clone the repo and create a virtual environment:

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate
pip install -r requirements.txt
```

3. Copy `.env.example` to `.env` and set `GROQ_API_KEY` (and optional SMTP values).
4. Run the app:

```bash
python -m uvicorn app.main:app --reload
```

Open http://127.0.0.1:8000. More detail is in [docs/SETUP.md](docs/SETUP.md).

## Branch and pull request flow

1. Create a branch from `main` (`feature/...` or `fix/...`).
2. Make focused changes; keep PRs small when possible.
3. Update docs if behavior or public APIs change.
4. Open a pull request using the PR template and describe **why** the change is needed.
5. Ensure the app still starts and a sample `/triage` call works for at least one mock order.

## Coding notes

- Keep secrets out of git. Never commit `.env`.
- Mock order and policy data live in `app/tools.py`. Prefer extending mocks over hard-coding scenarios elsewhere.
- Agent definitions and task wiring live in `app/crew.py`.
- FastAPI routes live in `app/main.py`; keep the public API stable or document breaking changes in `CHANGELOG.md` and `docs/API.md`.
- Prefer clear, small modules over large refactors unless agreed in the PR.

## Reporting issues

Use GitHub Issues with the bug or feature templates. Include order IDs, ticket text, and error messages when reporting bugs (redact API keys and emails).

## Code of conduct

By participating, you agree to follow the [Code of Conduct](CODE_OF_CONDUCT.md).
