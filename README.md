<div align="center">

# ✦ JobPilot AI

**Local-first job discovery, powered by a model that never leaves your machine.**

[![Status](https://img.shields.io/badge/status-prototype-blueviolet)](#-project-status)
[![Stack](https://img.shields.io/badge/stack-n8n%20%2B%20Ollama%20%2B%20nginx-4f46e5)](#-architecture)
[![Model](https://img.shields.io/badge/model-Llama%203.2%20·%201B-10284a)](#-architecture)
[![Sources](https://img.shields.io/badge/job%20boards-5%20%2B%20optional%20LinkedIn%2FIndeed-059669)](#-job-sources)
[![Docker](https://img.shields.io/badge/run%20with-Docker%20Compose-0db7ed)](#-quick-start)

UCA academic prototype · built by Anass Lamaalam

<img src="docs/images/app-discover.png" alt="JobPilot AI: Discover jobs screen with search, skill tags, KPIs and matched job cards" width="900">

</div>

---

JobPilot AI helps a job seeker **find jobs across several job boards at once**, **see at a glance which of each job's skills they already have**, **get a local-AI analysis of the fit**, and **apply with their CV in one click**. The AI comparison never goes to a third-party AI API.

The stack is deliberately small: **n8n** as the backend (three webhook workflows), **Ollama (Llama 3.2)** as the local reasoning engine, and a static **HTML/CSS/JS dashboard** served by nginx. It all runs with Docker Compose. There's no custom backend server, no paid API key and no cloud AI bill.

## Contents

- [Screens](#-screens)
- [Features](#-features)
- [Architecture](#-architecture)
- [n8n workflows](#-n8n-workflows)
- [Job sources](#-job-sources)
- [Quick start](#-quick-start)
- [Sending applications (Gmail)](#-sending-applications-gmail)
- [Performance notes](#-performance-notes-read-this-before-a-demo)
- [Repository structure](#-repository-structure)
- [API / webhook contracts](#-api--webhook-contracts)
- [Security and privacy](#-security-and-privacy)
- [Troubleshooting](#-troubleshooting)
- [Project status](#-project-status)
- [Academic deliverables](#-academic-deliverables)

## 🖼 Screens

| Discover jobs | My profile & CV |
| :--: | :--: |
| <img src="docs/images/app-discover.png" alt="Discover screen" width="430"> | <img src="docs/images/app-profile.png" alt="Profile and CV screen with drag-and-drop upload" width="430"> |
| **Applications** | **Local AI & sources** |
| <img src="docs/images/app-apply.png" alt="Applications screen" width="430"> | <img src="docs/images/app-sources.png" alt="Local AI and job sources status screen" width="430"> |

<p align="center"><img src="docs/images/app-mobile.png" alt="Phone layout with bottom tab bar" width="260"><br><sub>On phones the left menu becomes a bottom tab bar.</sub></p>

## 🧩 Features

| Feature | Status |
| --- | :--: |
| Search **5 job boards at once** (Remotive, Arbeitnow, RemoteOK, Jobicy, Himalayas), with results merged, de-duplicated and ranked | ✅ |
| **LinkedIn / Indeed / Glassdoor** listings through JSearch (Google for Jobs) | ✅ optional · needs a free RapidAPI key |
| Each job's skills shown as tags: **green = on your profile, grey = missing**; ring = share of the job's skills you have | ✅ |
| Your skills as clickable tags (include / exclude / add / remove); scores update live | ✅ |
| **CV upload** (drag & drop), stored only in the browser; **name, email, job title and skills read from the CV** (PDF, DOCX, TXT) | ✅ |
| Search keyword pre-filled from the job title in your CV | ✅ |
| Local AI fit analysis with Llama 3.2 via Ollama | ✅ needs Ollama + active workflow |
| **Smart apply**: if the listing contains an email, the application + CV goes straight to the company; otherwise you get the company's application page | ✅ always asks for confirmation |
| Application draft with your name and matched skills; "send test to myself" | ✅ |
| History of sent applications | ✅ stored in the browser |
| Shareable searches: `http://localhost:8080/?q=angular` | ✅ |
| Fully automatic sending with no review | ⛔ by design |
| Multi-user accounts / public deployment security | ⛔ local demo only |

## 🏗 Architecture

```mermaid
flowchart LR
  B["Browser dashboard<br/>localhost:8080"] -->|"/webhook/*"| N["nginx<br/>static files + reverse proxy"]
  N --> W["n8n<br/>3 webhook workflows"]
  W -->|search| J["Job boards<br/>Remotive · Arbeitnow · RemoteOK<br/>Jobicy · Himalayas · JSearch*"]
  W -->|match| O["Ollama<br/>Llama 3.2 · local"]
  W -->|send| G["Gmail SMTP<br/>app password"]
  B -. "CV kept in localStorage<br/>(never uploaded)" .- B
```

<sub>* JSearch (LinkedIn / Indeed via Google for Jobs) only answers once you add your own free key.</sub>

The frontend is plain HTML/CSS/JavaScript served as static files. n8n is the entire backend, reached through three production webhooks. Ollama runs in its own container; the AI step makes no outbound calls.

## 🔁 n8n workflows

These images are generated from the exported workflow JSON (`python docs/render_workflows.py`), so they always match what you import.

**1 · Search jobs**: `n8n/01-job-search.json` → `POST /webhook/jobpilot-search`

Queries every source in turn (a failing source is skipped, never fatal), then one Code node merges the results into one shape, filters by your keyword, removes duplicates and ranks them.

<img src="docs/images/workflow-job-search.svg" alt="Search Jobs workflow: Webhook, Validate Keyword, five job-board HTTP requests plus JSearch, Format Jobs, Respond" width="100%">

**2 · AI matching**: `n8n/02-ai-matching.json` → `POST /webhook/jobpilot-match`

Builds a strict scoring prompt and calls Ollama on the internal Docker network.

<img src="docs/images/workflow-ai-matching.svg" alt="AI Matching workflow: Webhook, Prepare Prompt, Ollama Generate, Format Analysis, Respond" width="100%">

**3 · Send application**: `n8n/03-send-application.json` → `POST /webhook/jobpilot-send`

Validates the request (it must be confirmed by the user, with valid addresses and a CV of 2 MB or less), sends one email through Gmail with the CV attached, and returns a clear error otherwise.

<img src="docs/images/workflow-send-application.svg" alt="Send Application workflow: Webhook, Validate Request, IF valid, Send Email with success and error branches to two Respond nodes" width="100%">

## 🌍 Job sources

| Source | What it adds | Key needed |
| --- | --- | :--: |
| [Remotive](https://remotive.com) | Remote jobs (its free API currently returns only the latest ~14) | – |
| [Arbeitnow](https://www.arbeitnow.com) | ~300 recent jobs, strong in Europe (Germany, France, …) | – |
| [RemoteOK](https://remoteok.com) | ~100 recent remote tech jobs | – |
| [Jobicy](https://jobicy.com) | Remote jobs by tag | – |
| [Himalayas](https://himalayas.app) | Remote jobs with real keyword search | – |
| [JSearch](https://rapidapi.com/letscrape-6bRBa3QguO5/api/jsearch) | **LinkedIn, Indeed, Glassdoor, ZipRecruiter…** via Google for Jobs | free RapidAPI key |

**LinkedIn and Indeed have no public job API, and their terms forbid scraping**, so JobPilot doesn't scrape them. JSearch is the legitimate route to their listings. To turn it on:

1. Create a free account at RapidAPI and subscribe to **JSearch** (free tier).
2. In n8n open **Credentials → JSearch RapidAPI key** and paste your key as the *value* (the header name `X-RapidAPI-Key` is already set).
3. Search again. The **Local AI & sources** screen shows it as online.

Each job links back to its original listing; credit the source and respect each API's usage limits.

## 🚀 Quick start

**Prerequisites:** Docker Desktop (WSL2) or Docker Engine · 8 GB RAM minimum (16 GB comfortable) · a few GB of disk · ports `5678` and `8080` free.

```powershell
# 1. From the repo root, start everything
docker compose up -d
docker compose ps

# 2. Pull the local model (first run only, ~1.3 GB)
docker compose exec ollama ollama pull llama3.2:1b
```

**3. Import the workflows.** Open **http://localhost:5678**, finish the n8n owner setup, then import `n8n/01-job-search.json`, `n8n/02-ai-matching.json` and `n8n/03-send-application.json`.

**4. Activate all three.** n8n imports workflows as *inactive*, and an inactive workflow's webhook returns `404`. Click **Activate** (newer n8n says **Publish**) on each one.

**5. Try it.** Open **http://localhost:8080**. Go to **My profile & CV**, drop your CV, then **Discover jobs → Search jobs**.

> 💡 A `404` on a `/webhook/...` call almost always means step 4 was skipped.

```bash
docker compose down       # stop (keeps data volumes)
docker compose up -d      # start again
docker compose logs --tail=80 n8n
```

**Don't run `docker compose down -v`** unless you want to delete n8n's saved workflows and the downloaded model.

**Forgot the n8n password?** Run `docker compose exec n8n n8n user-management:reset`, then `docker compose restart n8n` and create a new owner. Workflows and credentials are kept.

## ✉ Sending applications (Gmail)

1. Turn on 2-Step Verification on your Google account, then create an **app password** at https://myaccount.google.com/apppasswords. Your normal Gmail password is refused (error `534`).
2. In n8n open **Credentials → JobPilot Gmail SMTP**: user = your Gmail address, password = the app password (host `smtp.gmail.com`, port `465`, SSL on are preset).
3. In the dashboard, make sure **Your email** is that same Gmail address, then use **Send test to myself** first.

When a listing contains an email (including disguised ones like `jobs [at] acme [dot] io`), **Apply** sends to that address. Otherwise the button becomes **Open company application page**. You always confirm before anything is sent.

## ⚡ Performance notes (read this before a demo)

- **The first AI request is slow.** Ollama loads the model from disk first. On an 8 GB laptop, give Docker's WSL2 VM a fixed share in `%UserProfile%\.wslconfig` (e.g. `memory=4GB`, `swap=4GB`), then `wsl --shutdown` and restart Docker Desktop. Giving it too much (e.g. 6 GB of 8 GB) starves Windows.
- **CPU-only inference is slow.** This repo uses `llama3.2:1b` because the 3B model could take minutes per answer on a laptop without a GPU. With a GPU, or 16 GB+ of RAM, you can switch back to `llama3.2:3b` in the `Prepare Prompt` node.
- Timeouts are 600 s in both `web/nginx.conf` (`proxy_read_timeout`) and the `Ollama Generate` node. A timeout shows up as "no response", which looks like a bug but just means the clock is too short for the hardware.
- A search takes ~5–20 s because it queries every job board.

## 📁 Repository structure

```text
JobPilotAI/
├── README.md
├── docker-compose.yml
├── web/
│   ├── index.html                 # dashboard (4 screens) and all browser logic
│   └── nginx.conf                 # static files + reverse proxy /webhook/ → n8n
├── n8n/
│   ├── 01-job-search.json         # multi-source search workflow
│   ├── 02-ai-matching.json        # local AI workflow
│   ├── 03-send-application.json   # reviewed email sending with CV attachment
│   └── build_workflows.py         # original generator (out of date; edit the JSON instead)
└── docs/
    ├── images/                    # screenshots + generated workflow diagrams
    ├── render_workflows.py        # draws docs/images/workflow-*.svg from n8n/*.json
    ├── FUNCTIONAL_SPECIFICATION.md
    ├── SETUP_GUIDE.md
    ├── TECHNICAL_ARCHITECTURE.md
    ├── GOOGLE_INTEGRATIONS.md
    └── TEST_PLAN.md
```

## 🔌 API / webhook contracts

All are **POST** endpoints, reached through nginx:

| Endpoint | Body | Response |
| --- | --- | --- |
| `/webhook/jobpilot-search` | `{ "keyword": "angular" }` | `{ "keyword", "jobs": [{ id, title, company_name, candidate_required_location, url, category, tags[], description, posted, source }], "sources": [{ name, ok, fetched, matched }] }` |
| `/webhook/jobpilot-match` | `{ "skills": "C#, .NET", "jobTitle": "...", "jobDescription": "..." }` | `{ "analysis": "..." }` |
| `/webhook/jobpilot-send` | `{ "confirmed": true, "from", "fromName", "to", "subject", "body", "cv": { "name", "mimeType", "base64" } \| null }` | `{ "sent": true, "to", "at" }` or HTTP 400 `{ "sent": false, "error" }` |

The AI analysis is free text; any score it gives is a **heuristic, not a hiring probability**.

## 🔒 Security and privacy

- Docker ports are bound to `127.0.0.1`. This is a local setup, not a public deployment.
- The webhooks have **no authentication**. Don't expose them to the internet without access control, rate limiting and HTTPS.
- Your **CV stays in the browser's `localStorage`** (max 2 MB). It's read in the browser (pdf.js / JSZip from cdnjs) and leaves the machine only attached to an email you confirm.
- **No automatic sending.** Each email needs a click plus a confirmation dialog showing sender, recipient, subject and attachment, and the n8n workflow rejects any request without `confirmed: true`.
- Job searches send only your keyword to the job boards.
- Never commit credentials, real CVs or exported n8n credentials. Use fictional data in demos.

## 🛠 Troubleshooting

| Symptom | Check |
| --- | --- |
| Dashboard says *Search failed* / webhook 404 | Import **and activate** the workflows ([Quick start](#-quick-start) step 4) |
| Same jobs for every keyword | You're on an old `01-job-search.json`; re-import the multi-source version |
| A source shows *not available* | That API is down or rate-limited; the others still work. JSearch is off until you add a key |
| "Analyze with AI" never answers | See [Performance notes](#-performance-notes-read-this-before-a-demo) |
| `534 Application-specific password required` | Use a Gmail **app password**, not your normal password |
| Email "sent" but not received | Check the recipient's Junk folder and your Gmail **Sent** folder |
| Forgot the n8n login | `docker compose exec n8n n8n user-management:reset` |
| Windows freezes / containers get killed | Lower `memory=` in `.wslconfig` (see Performance notes) |

## 📋 Project status

A working prototype, verified end-to-end on an 8 GB laptop: the stack boots, all three workflows run once activated, search returns 30–40 jobs from five boards, the 1B model answers, and applications with the CV attached are delivered through Gmail. Still open: structured AI output, authentication, and Google Sheets tracking ([`docs/GOOGLE_INTEGRATIONS.md`](docs/GOOGLE_INTEGRATIONS.md)).

## 🎓 Academic deliverables

UCA's n8n assignment asks for **at least one AI service, three external non-AI services, a human interaction point, responsible use, a sticky note with project and author, exported JSON, and a 4–6 minute video**. JobPilot AI now covers:

- **AI service:** local Llama 3.2 through Ollama.
- **External non-AI services:** five public job-board APIs and Gmail (SMTP), plus optional JSearch.
- **Human interaction:** the dashboard, with review and confirmation before every send.
- **Responsible use:** no scraping of sites that forbid it, local AI, CV kept in the browser, explicit consent before sending.
- **Sticky notes:** one in every workflow.
- **Exported JSON:** the three files in `n8n/`.

See [Functional Specification](docs/FUNCTIONAL_SPECIFICATION.md), [Test Plan](docs/TEST_PLAN.md) and [Setup Guide](docs/SETUP_GUIDE.md).

## License

No license file is supplied. Add one after reviewing third-party dependencies and your intended use.
