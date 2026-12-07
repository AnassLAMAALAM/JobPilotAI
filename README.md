<div align="center">

# ✦ JobPilot AI

**Local-first job discovery, powered by a model that never leaves your machine.**

[![Status](https://img.shields.io/badge/status-prototype-blueviolet)](#-project-status)
[![Stack](https://img.shields.io/badge/stack-n8n%20%2B%20Ollama%20%2B%20nginx-2563eb)](#-architecture)
[![Model](https://img.shields.io/badge/model-Llama%203.2%20·%203B-10284a)](#-architecture)
[![Docker](https://img.shields.io/badge/run%20with-Docker%20Compose-0db7ed)](#-quick-start)
[![License](https://img.shields.io/badge/license-none%20yet-lightgrey)](#-license)

UCA academic prototype · built by Anass Lamaalam

</div>

---

JobPilot AI helps a job seeker **discover publicly listed remote vacancies**, **compare a job description against a skills profile using a local language model**, and **prepare a reviewable application draft** — without sending a single byte of that comparison to a third-party AI API.

The stack is deliberately small: **n8n** as a lightweight backend, **Ollama (Llama 3.2 · 3B)** as the local reasoning engine, and a static **HTML/CSS/JS dashboard**, all wired together with Docker Compose. No ASP.NET backend, no paid API key, no cloud AI bill.

> 🧭 **Where things actually stand:** job search and the local AI matching pipeline both work end-to-end in source. Getting there needs Docker running, the model pulled, and both n8n workflows imported **and activated**. Gmail and Google Sheets are designed (see [`docs/GOOGLE_INTEGRATIONS.md`](docs/GOOGLE_INTEGRATIONS.md)) but **not wired into the shipped workflows yet** — see [Project status](#-project-status) below.

## Contents

- [Why it's built this way](#why-its-built-this-way)
- [Features](#-features)
- [Architecture](#-architecture)
- [Quick start](#-quick-start)
- [Performance notes](#-performance-notes-read-this-before-a-demo)
- [Repository structure](#-repository-structure)
- [API / webhook contracts](#-api--webhook-contracts)
- [Google Sheets and Gmail](#-google-sheets-and-gmail)
- [Security and privacy](#-security-and-privacy)
- [Troubleshooting](#-troubleshooting)
- [Project status](#-project-status)
- [Academic deliverables](#-academic-deliverables)

## Why it's built this way

Most "AI job assistant" demos quietly ship your CV and the job description to a hosted model. JobPilot AI inverts that: the matching step runs **entirely on your machine** through Ollama, so nothing about your skills or the roles you're looking at leaves localhost. n8n plays backend-without-a-backend — three webhook-driven workflows instead of a hand-rolled API server — which keeps the whole thing inspectable in a visual editor instead of buried in code.

## 🧩 Features

| Feature | Status |
| --- | :--: |
| Search public Remotive jobs by keyword | ✅ Implemented |
| View job title, company, location and original listing | ✅ Implemented |
| Compare skills with a job using local Llama 3.2 | ✅ Implemented · needs Ollama + active workflow |
| Generate a basic editable application email template | ✅ Implemented in-browser (not AI-generated) |
| Copy an application draft | ✅ Implemented |
| Google Sheets job tracking | 🧪 Designed, not wired in |
| Gmail draft creation | 🧪 Designed, not wired in |
| CV upload, storage and automatic sending | ⛔ Not implemented (by design) |
| Multi-user accounts / public deployment security | ⛔ Not implemented (local demo only) |

## 🏗 Architecture

```text
Browser (http://localhost:8080)
   │ POST /webhook/jobpilot-search        │ POST /webhook/jobpilot-match
   ▼                                       ▼
nginx reverse proxy ─────────────────▶ n8n (http://n8n:5678)
                                         │                   │
                                         ▼                   ▼
                                  Remotive API          Ollama API
                                                      (llama3.2:3b)

Planned:  n8n ──▶ Google Sheets  ·  n8n ──▶ Gmail draft (after human review)
```

The frontend is plain HTML/CSS/JavaScript — **not Angular** — served as static files. n8n is the entire backend, reached through two production webhooks. Ollama runs locally, inside its own container, with no outbound calls for the matching step itself.

## 🚀 Quick start

**Prerequisites:** Docker Desktop (WSL2/Linux containers) or Docker Engine on Linux · ~16 GB RAM recommended for comfortable headroom · a few GB free disk for images/model · ports `5678` and `8080` free.

```powershell
# 1. From the repo root, start everything
docker compose up -d
docker compose ps

# 2. Pull the local model (first run only, ~2 GB download)
docker compose exec ollama ollama pull llama3.2:3b
docker compose exec ollama ollama list
```

**3. Import the workflows.** Open **http://localhost:5678**, finish the n8n owner setup, then import:

- `n8n/01-job-search.json`
- `n8n/02-ai-matching.json`

**4. Activate both workflows.** This is the step that's easiest to miss — n8n imports workflows as *inactive*, and an inactive workflow's production webhook returns `404`. Click **Activate** (older n8n says **Publish**) on each one after saving it.

**5. Try it.** Open **http://localhost:8080**, search `dotnet`, click **Analyze this job**, and review the result.

> 💡 A `404` on either `/webhook/...` call almost always means step 4 was skipped, or the webhook path in n8n doesn't match `jobpilot-search` / `jobpilot-match` exactly.

### Stop and restart

```bash
docker compose down       # stops containers; keeps data volumes
docker compose up -d      # starts again
docker compose logs --tail=80 n8n
```

**Do not run `docker compose down -v`** unless you deliberately want to delete n8n's saved workflows and the downloaded Ollama model.

## ⚡ Performance notes (read this before a demo)

Local inference trades a cloud bill for depending on your own hardware, and that trade is worth knowing about *before* you're demoing live:

- **First request after starting the stack is slow.** Ollama has to read the ~2 GB model off disk and run a warm-up pass before it can answer anything. On a machine with limited RAM (Docker Desktop's WSL2 VM defaults to ~50% of host RAM — on an 8 GB laptop that's under 4 GB shared across n8n, Ollama *and* the model), that first load can take several minutes instead of seconds, because the container is paging rather than just reading once. **Give the WSL2 VM more headroom** by creating `%UserProfile%\.wslconfig` with:

  ```ini
  [wsl2]
  memory=6GB
  ```

  then `wsl --shutdown` and restart Docker Desktop. This alone turns a multi-minute stall into a load that mostly stays resident in RAM.

- **CPU-only inference is genuinely slow on modest hardware.** Once warm, this project's 3B model can still spend several seconds generating *each token* on a thin-and-light laptop CPU (no dedicated GPU). A short "Hello" may return in under a minute; a full multi-sentence match analysis can run well past the default timeouts baked into this repo (`n8n`'s HTTP Request node and `nginx`'s `proxy_read_timeout`, both 180s).
- **If a live demo needs to be snappy**, the two levers that actually move the needle are: (a) run on a machine with a dedicated GPU Ollama can use, or (b) swap `llama3.2:3b` for a smaller model (e.g. `llama3.2:1b`) in both the Ollama pull step and the `Prepare Prompt` node of `02-ai-matching.json` — accuracy drops a bit, latency drops a lot.
- Either way, **raise the timeouts** in `web/nginx.conf` (`proxy_read_timeout`) and the `Ollama Generate` node's `options.timeout` if your hardware's cold-start or per-token time runs past 180s — a timeout there surfaces to the user as "no response at all," which looks like a bug but is really just a clock that's too short for the box it's running on.

## 📁 Repository structure

```text
JobPilotAI/
├── README.md
├── docker-compose.yml
├── .gitignore
├── web/
│   ├── index.html             # responsive dashboard and browser logic
│   └── nginx.conf              # reverse-proxy /webhook/ to n8n
├── n8n/
│   ├── 01-job-search.json      # search workflow
│   ├── 02-ai-matching.json     # local AI workflow
│   └── build_workflows.py      # workflow generator/source utility
└── docs/
    ├── FUNCTIONAL_SPECIFICATION.md
    ├── SETUP_GUIDE.md
    ├── TECHNICAL_ARCHITECTURE.md
    ├── GOOGLE_INTEGRATIONS.md
    └── TEST_PLAN.md
```

## 🔌 API / webhook contracts

The frontend calls these **POST** endpoints through nginx:

| Endpoint | Body | Response |
| --- | --- | --- |
| `/webhook/jobpilot-search` | `{ "keyword": "dotnet" }` | `{ "jobs": [...] }` |
| `/webhook/jobpilot-match` | `{ "skills": "C#, .NET", "jobTitle": "...", "jobDescription": "..." }` | `{ "analysis": "..." }` |

The AI analysis is free-form text. Any match percentage it mentions is a **heuristic, not a hiring probability**. Details in [`docs/TECHNICAL_ARCHITECTURE.md`](docs/TECHNICAL_ARCHITECTURE.md).

## 📊 Google Sheets and Gmail

Google OAuth requires configuring APIs and credentials in your own Google Cloud project — no Google secrets ship with this repo. Full steps in [`docs/GOOGLE_INTEGRATIONS.md`](docs/GOOGLE_INTEGRATIONS.md). **Not yet connected** in the included n8n workflows.

## 🔒 Security and privacy

- Docker ports are bound to `127.0.0.1` — this is a local-dev setup, not a public deployment.
- The starter webhooks have **no authentication**. Don't expose this to the internet without access controls, request validation, rate limiting and HTTPS.
- Never commit credentials, real CVs, OAuth secrets or exported n8n credentials.
- Use fictional/sanitized candidate information for demos.
- There is no automatic job application or CV sending, by design. Always review the recipient, message and attachment before any future sending feature.
- Remotive jobs belong to their original publishers — link to the original posting, credit the source, respect API usage limits.

## 🛠 Troubleshooting

| Symptom | Check |
| --- | --- |
| `docker` not found | Install/start Docker Desktop, reopen terminal |
| n8n doesn't open | `docker compose ps`; `docker compose logs --tail=80 n8n` |
| Dashboard returns 404 for a webhook | Import **and activate/publish** the matching workflow — see [Quick start](#-quick-start) step 4 |
| "Analyze this job" never responds | See [Performance notes](#-performance-notes-read-this-before-a-demo) — likely a slow cold model load or a timeout that's too short for your hardware |
| AI model not found | `docker compose exec ollama ollama pull llama3.2:3b` |
| Ollama unreachable | Confirm the container is running; the in-network URL is `http://ollama:11434`, not `localhost` |
| No job results | Try another keyword; check Remotive availability and usage limits |
| OAuth fails | Use the exact n8n callback URL and confirm Google test-user settings |

## 📋 Project status

This is a working prototype, verified end-to-end: Docker stack boots, both workflows run once activated, the model answers once loaded, and the dashboard renders results and drafts correctly. What it is **not** yet is a finished product — Sheets/Gmail integration, structured AI output, auth, and demo-grade response latency on low-end hardware are all open work, tracked honestly rather than glossed over. See [`docs/FUNCTIONAL_SPECIFICATION.md`](docs/FUNCTIONAL_SPECIFICATION.md) and [`docs/TEST_PLAN.md`](docs/TEST_PLAN.md) for the full requirement-by-requirement breakdown.

## 🎓 Academic deliverables

UCA's n8n assignment requires **at least one AI service, three external non-AI services, a human interaction point, responsible use, a sticky note with project and author, exported JSON, and a 4–6 minute video**. The starter includes local AI, a public job API, a web interaction and sticky notes. **Google Sheets and Gmail still need to be implemented and demonstrated** to reach the three-external-services requirement.

See [Functional Specification](docs/FUNCTIONAL_SPECIFICATION.md), [Test Plan](docs/TEST_PLAN.md) and [Setup Guide](docs/SETUP_GUIDE.md).

## License

No license file is supplied. Add one after reviewing third-party dependencies and your intended use before inviting external contributions.
