# Changelog

All notable changes to this project are documented in this file.

## [0.1.0] - 2026-11-29

### Added

- FastAPI app with web UI, `/health`, and `POST /triage`
- Four-agent CrewAI pipeline: triage, order investigation, policy resolution, customer reply
- Mock orders `A-1001`–`A-1010` and policy tools
- Optional SMTP email delivery of triage results
- Docker image and run instructions
- Open-source docs: LICENSE (MIT), CONTRIBUTING, CODE_OF_CONDUCT, SECURITY, GitHub issue/PR templates
- Engineering docs under `docs/` (architecture, API, setup, agents)
- `.env.example` for local configuration

### Fixed

- Depend on `crewai[litellm]` so Groq model IDs initialize correctly under current CrewAI
