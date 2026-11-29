# Security Policy

## Supported versions

This project is provided as a sample / demonstration application. Security fixes are applied on the latest `main` branch.

## Reporting a vulnerability

Do **not** open a public GitHub issue for security-sensitive reports.

Email the maintainers at **security@veltrixsystems.com** (or open a private security advisory on GitHub if available) with:

- A short description of the issue
- Steps to reproduce
- Impact assessment if known
- Whether you have a suggested fix

Please allow a reasonable time for assessment before public disclosure.

## Secrets and credentials

- Never commit `.env`, API keys, SMTP passwords, or tokens.
- Use `.env.example` as a template only; real values stay local or in your secret store.
- If a key is leaked, revoke it immediately (Groq console, Google App Passwords, GitHub tokens) and create a new one.
- Docker images must not bake in secrets; pass them at runtime with `--env-file` or platform secrets.

## Application notes

- Order and policy data in this repo are **mock** data for demos.
- The FastAPI CORS middleware currently allows all origins (`*`) for local demos; tighten this before any production deployment.
- LLM responses are model-generated; treat them as assistive output, not an authoritative financial system of record.
