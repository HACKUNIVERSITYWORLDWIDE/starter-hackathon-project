# SOCMIND

**SOCMIND helps future SOC analysts practise incident response by putting them inside a simulated attack.**

A Cyber Defense Simulator built for 305 CodeFest Edition, December 2026.

> **Status: foundation.** The app shell, API skeleton, incident model and detection
> engine work. Dashboard sections are placeholders. See [what works today](docs/architecture.md#status).

## What it does

The finished simulator will take an analyst through one loop:

1. A scenario generates security events, and detection rules turn them into alerts.
2. The analyst investigates the evidence and decides how to respond.
3. SOCMIND records each decision, scores it and produces an incident report.

AI suggestions are always kept apart from verified facts. Only an analyst can confirm a finding.

## How we built it

| Part | Technology | Role |
|------|------------|------|
| Frontend | Next.js, TypeScript (strict), Tailwind CSS | Analyst workspace |
| Backend | Python, FastAPI, Pydantic | Incidents, history, API |
| Detection | Python, YAML rules | Deterministic alerts |
| AI | Gemma (planned) | Explains incidents |
| Analytics | Snowflake (planned) | History and trends |

More in [docs/architecture.md](docs/architecture.md).

## Run it locally

You need Git, Node.js 22 or newer and Python 3.12 or newer. No API keys are needed.

```bash
git clone https://github.com/Mateuszl28/socmind.git
cd socmind
```

**Backend** (from the repository root):

```powershell
# Windows PowerShell
python -m venv backend/.venv
backend/.venv/Scripts/python -m pip install -r backend/requirements-dev.txt
backend/.venv/Scripts/python -m uvicorn app.main:app --app-dir backend --port 8020
```

On macOS and Linux use `backend/.venv/bin/python` instead.

**Frontend** (in a second terminal):

```bash
cd frontend
npm ci
npm run dev
```

Open http://localhost:3000. The sidebar should show **API online**.
API documentation is at http://localhost:8020/docs.

**Docker:** `docker compose up --build` starts both services.

To change settings, copy `.env.example` to `.env`. For local frontend development, put
`NEXT_PUBLIC_API_URL` in `frontend/.env.local`.

## Checks

```powershell
cd backend
.venv/Scripts/python -m pytest
.venv/Scripts/python -m ruff check . ../detection
.venv/Scripts/python -m mypy app ../detection tests
```

```bash
cd frontend
npm run lint
npm run typecheck
npm run build
```

## Repository map

```
frontend/       Next.js app
backend/        FastAPI app and tests
detection/      detection engine and rules
ai/             Gemma client, prompts, evaluation (planned)
snowflake/      draft analytics schema (planned)
docs/           architecture
devpost/        Devpost submission guide
prototype/      setup guide
presentation/   pitch guide
demo-video/     video guide
```

## Submission checklist

- [x] Repository is public and forked from the official starter
- [ ] Working prototype
- [ ] Devpost write-up
- [ ] Prototype guide
- [ ] Presentation
- [ ] Demo video
- [ ] Submitted on Devpost
