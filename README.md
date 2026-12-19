<div align="center">

<img src="docs/images/logo.svg" alt="JobPilot AI" width="340">

### Find the jobs that fit your skills in seconds, with an AI that never leaves your machine.

[![Status](https://img.shields.io/badge/status-working%20prototype-7c3aed)](#-project-status)
[![Job sources](https://img.shields.io/badge/job%20sources-6%20incl.%20LinkedIn%20%26%20Indeed-059669)](#-job-sources)
[![Local AI](https://img.shields.io/badge/AI-Llama%203.2%20·%20local-4f46e5)](#-architecture)
[![Backend](https://img.shields.io/badge/backend-n8n-ea4b71)](#-n8n-workflows)
[![Docker](https://img.shields.io/badge/run%20with-Docker%20Compose-0db7ed)](#-quick-start)
[![Email](https://img.shields.io/badge/emails-designed%20HTML-f59e0b)](#-the-application-email)
[![Start](https://img.shields.io/badge/start-one%20click%20(.bat)-10b981)](#-quick-start)

<sub>UCA academic prototype · built by <b>Anass Lamaalam</b></sub>

<br>

<img src="docs/images/banner.png" alt="JobPilot AI: search LinkedIn, Indeed and 5 remote job boards at once, with an instant skill match and a private local AI analysis" width="900">

</div>

<br>

<div align="center">

| 🔎 **6** | 💼 **~30** | 🧠 **0 €** | ✉️ **1 click** | 🙋 **100 %** |
| :--: | :--: | :--: | :--: | :--: |
| job sources per search | LinkedIn / Indeed jobs per search | cloud AI cost (local Llama 3.2) | to apply with your CV | of emails confirmed by you |

</div>

---

## 💡 Why JobPilot AI?

Job hunting means opening ten tabs, reading hundreds of listings, and guessing which ones actually match what you can do. **JobPilot AI does that sorting for you:**

- 🔎 **One search, six sources.** LinkedIn, Indeed and other boards (through JSearch), plus Remotive, Arbeitnow, RemoteOK, Jobicy and Himalayas, merged and de-duplicated.
- 🎯 **Your match, instantly.** Every job gets a match percentage based on *your* skill tags, with green chips for the skills you have and grey chips for the ones it asks for.
- 🧠 **Private AI analysis.** A local **Llama 3.2** model (via Ollama) explains the fit. Your profile is never sent to a cloud AI.
- ✉️ **Apply in one click.** If a listing contains an email, JobPilot sends a **professionally designed email** with your CV attached. Otherwise it opens the company's application page. You always confirm first.
- 📊 **Never lose track.** Every application is saved as a row in your own **Google Sheet**.

No paid API, no cloud AI bill and no custom backend server: just **n8n**, **Ollama** and a static dashboard, all in Docker.

## Contents

- [How it works](#-how-it-works)
- [Screens](#-screens)
- [Features](#-features)
- [Architecture](#-architecture)
- [n8n workflows](#-n8n-workflows)
- [Job sources](#-job-sources)
- [Quick start](#-quick-start)
- [The application email](#-the-application-email)
- [Sending applications (Gmail)](#-sending-applications-gmail)
- [Google Sheets tracker](#-google-sheets-tracker)
- [Performance notes](#-performance-notes)
- [API / webhook contracts](#-api--webhook-contracts)
- [Security and privacy](#-security-and-privacy)
- [Troubleshooting](#-troubleshooting)
- [Repository structure](#-repository-structure)
- [Project status](#-project-status)
- [Academic deliverables](#-academic-deliverables)

## 🧭 How it works

| | Step | What happens |
| :--: | --- | --- |
| **1** | **Add your profile** | Drop your CV (PDF, DOCX or TXT). Your name, email, job title and skills are read **in the browser**, and the CV never leaves your computer unless you send it. |
| **2** | **Search** | Type a role like `angular`, or **leave the box empty** to search with your skill tags. Six sources are queried at once. |
| **3** | **Filter** | Sort by match, then narrow down by **source** (LinkedIn, Indeed, Himalayas…) and by **how to apply**: **✉ Apply by email** shows only the jobs you can apply to by email, **↗ Apply on website** the rest. Results are split into pages of 10. |
| **4** | **Analyze** | Click **Analyze with AI** on a job. The local model returns a score, the matching and missing skills, and a short explanation. |
| **5** | **Apply** | Review the generated message, attach your CV and confirm. The company receives a designed HTML email; the application is logged in Google Sheets. |

## 🖼 Screens

| Discover jobs | My profile & CV |
| :--: | :--: |
| <img src="docs/images/app-discover.png" alt="Discover screen: search bar, skill tags, KPIs, filters by apply method and by source, and matched job cards" width="430"> | <img src="docs/images/app-profile.png" alt="Profile and CV screen with drag-and-drop upload" width="430"> |
| **Applications** | **Local AI & sources** |
| <img src="docs/images/app-apply.png" alt="Applications screen with message draft, CV attachment and sent history" width="430"> | <img src="docs/images/app-sources.png" alt="Local AI model and job source status screen" width="430"> |

<p align="center"><img src="docs/images/app-mobile.png" alt="Phone layout with a bottom tab bar" width="260"><br><sub>On phones the side menu becomes a bottom tab bar.</sub></p>

## 🧩 Features

| Feature | Status |
| --- | :--: |
| Search **6 sources at once**: Remotive, Arbeitnow, RemoteOK, Jobicy, Himalayas, and **LinkedIn / Indeed / Glassdoor / Monster…** through JSearch | ✅ JSearch needs a free key |
| **Empty search = search by your skill tags** (one request, up to 5 skills) | ✅ |
| Up to **150 jobs** per search, merged, de-duplicated and ranked (JSearch reads **3 pages ≈ 30 LinkedIn / Indeed jobs**) | ✅ |
| **Instant match %** per job, with green (you have it) and grey (missing) skill chips | ✅ |
| **Filter by source** (top 7 shown, "+N more" for the rest) and by **apply by email / on website** | ✅ |
| **Pagination**: 10 jobs per page | ✅ |
| Skill tags you can include, exclude, add or remove; scores update live | ✅ |
| **CV upload** (drag & drop), read in the browser: name, email, job title and skills (PDF, DOCX, TXT) | ✅ |
| **Local AI fit analysis** with Llama 3.2 via Ollama, using a strict scoring prompt (score, matching skills, missing skills, explanation) | ✅ |
| **Smart apply**: email the company with your CV when the listing has an address, otherwise open its application page | ✅ always confirmed |
| **Designed HTML email**: gradient header, job card with "Ver la oferta" link, CV chip, signature (plain-text copy included) | ✅ new |
| "Send test to myself" (with a yellow **PRUEBA** banner) and a history of sent applications | ✅ |
| **One-click start** with `start-jobpilot.bat` (Windows) | ✅ new |
| **Google Sheets tracker**: one row per application (date, job, company, source, email or website, match %, status, link) | ✅ needs a Google sign-in in n8n |
| Shareable searches: `http://localhost:8080/?q=angular` | ✅ |
| Fully automatic sending with no review | ⛔ by design |
| Multi-user accounts / public deployment | ⛔ local demo only |

## 🏗 Architecture

```mermaid
flowchart LR
  B["Browser dashboard<br/>localhost:8080"] -->|"/webhook/*"| N["nginx<br/>static files + reverse proxy"]
  N --> W["n8n<br/>4 webhook workflows"]
  W -->|search| J["Job sources<br/>Remotive · Arbeitnow · RemoteOK<br/>Jobicy · Himalayas · JSearch*"]
  W -->|match| O["Ollama<br/>Llama 3.2 · local"]
  W -->|send| G["Gmail SMTP<br/>app password"]
  W -->|log| S["Google Sheets<br/>Applications tab"]
  B -. "CV kept in localStorage<br/>(never uploaded)" .- B
```

<sub>* JSearch (LinkedIn, Indeed… via Google for Jobs) answers once you add your own free RapidAPI key.</sub>

The dashboard is plain **HTML/CSS/JavaScript** served by nginx. **n8n is the whole backend**, reached through four production webhooks. Ollama runs in its own container, and the AI step makes no outbound calls.

## 🔁 n8n workflows

These diagrams are generated from the exported workflow JSON (`python docs/render_workflows.py`), so they always match what you import.

**1 · Search jobs**: `n8n/01-job-search.json` → `POST /webhook/jobpilot-search`

Queries every source in turn (a failing source is skipped, never fatal). A Code node then merges everything into one shape, filters by keyword, removes duplicates and ranks the results.

<img src="docs/images/workflow-job-search.svg" alt="Search Jobs workflow: Webhook, Validate Keyword, five job-board HTTP requests plus JSearch, Format Jobs, Respond" width="100%">

**2 · AI matching**: `n8n/02-ai-matching.json` → `POST /webhook/jobpilot-match`

Builds a strict scoring prompt (no credit for skills you didn't list, and a low score when nothing matches) and calls Ollama on the internal Docker network.

<img src="docs/images/workflow-ai-matching.svg" alt="AI Matching workflow: Webhook, Prepare Prompt, Ollama Generate, Format Analysis, Respond" width="100%">

**3 · Send application**: `n8n/03-send-application.json` → `POST /webhook/jobpilot-send`

Validates the request (user confirmation, valid addresses, CV of 2 MB or less), builds a **designed HTML email** (plus a plain-text copy), sends it through Gmail with the CV attached, and returns a clear error otherwise.

<img src="docs/images/workflow-send-application.svg" alt="Send Application workflow: Webhook, Validate Request, IF valid, Send Email with success and error branches" width="100%">

**4 · Log application**: `n8n/04-log-application.json` → `POST /webhook/jobpilot-log`

After a real application (an email sent, or the company's page opened; never a test email), the dashboard sends one row here. The workflow cleans it, neutralises anything a spreadsheet could treat as a formula, and appends it to the **Applications** tab as plain text. If it fails, the application itself is not affected.

## 🌍 Job sources

| Source | What it adds | Key needed |
| --- | --- | :--: |
| [JSearch](https://rapidapi.com/letscrape-6bRBa3QguO5/api/jsearch) | **LinkedIn, Indeed, Glassdoor, ZipRecruiter, Monster…** via Google for Jobs | free RapidAPI key |
| [Himalayas](https://himalayas.app) | Remote jobs with real keyword search | – |
| [Arbeitnow](https://www.arbeitnow.com) | ~300 recent jobs, strong in Europe | – |
| [RemoteOK](https://remoteok.com) | ~100 recent remote tech jobs | – |
| [Jobicy](https://jobicy.com) | Remote jobs by tag | – |
| [Remotive](https://remotive.com) | Remote jobs (the free API returns the latest ~14) | – |

**LinkedIn and Indeed have no public job API, and their terms forbid scraping**, so JobPilot never scrapes them. JSearch is the legitimate route to their listings. To turn it on:

1. Create a free RapidAPI account, open **JSearch → Pricing** and subscribe to **Basic** (free, 200 requests per month).
2. Copy the `X-RapidAPI-Key` from the **Endpoints** tab. It must belong to the app you subscribed with, or RapidAPI answers *"You are not subscribed to this API"*.
3. In n8n open **Credentials → JSearch RapidAPI key** and paste the key as the *value*. The header name `X-RapidAPI-Key` is already set.
4. Search again. **Local AI & sources** shows JSearch as online, and jobs are labelled with their real source (LinkedIn, Indeed…).

> ℹ️ JSearch API **v5** serves job search at `/search-v2` and returns `data.jobs`. The workflow uses that endpoint and still accepts the older format.

Each job links back to its original listing. Credit the source and respect each API's usage limits.

## 🚀 Quick start

**Prerequisites:** Docker Desktop (WSL2) or Docker Engine · 8 GB RAM minimum (16 GB comfortable) · a few GB of disk · ports `5678` and `8080` free.

> 🖱 **Windows, the easy way:** double-click **`start-jobpilot.bat`**. It starts Docker Desktop if needed, runs `docker compose up -d`, downloads the AI model the first time and opens the dashboard and n8n. Forgot the n8n password? Double-click **`reset-n8n-login.bat`**.

**Manual start:**

```powershell
# 1. From the repo root, start everything
docker compose up -d
docker compose ps

# 2. Pull the local model (first run only, ~1.3 GB)
docker compose exec ollama ollama pull llama3.2:1b
```

**3. Import the workflows.** Open **http://localhost:5678**, finish the n8n owner setup, then import `n8n/01-job-search.json`, `n8n/02-ai-matching.json`, `n8n/03-send-application.json` and `n8n/04-log-application.json`.

**4. Activate them.** n8n imports workflows as *inactive*, and an inactive webhook returns `404`. Click **Activate** (newer n8n: **Publish**) on the first three. Publish the fourth after the [Google Sheets setup](#-google-sheets-tracker).

**5. Try it.** Open **http://localhost:8080**, go to **My profile & CV**, drop your CV, then **Discover jobs → Search jobs**.

> 💡 A `404` on `/webhook/...` almost always means step 4 was skipped.

```bash
docker compose down       # stop (keeps data volumes)
docker compose up -d      # start again
docker compose logs --tail=80 n8n
```

⚠️ **Don't run `docker compose down -v`** unless you want to delete n8n's saved workflows, credentials and the downloaded model.

**Forgot the n8n password?** Run `docker compose exec n8n n8n user-management:reset`, then `docker compose restart n8n` and create a new owner. Workflows and credentials are kept.

## 💌 The application email

Companies don't receive a plain block of text. The **Validate Request** node of workflow 3 turns your message into a clean, branded email that works in Gmail and Outlook:

<p align="center"><img src="docs/images/email-preview.png" alt="Designed application email: purple JobPilot AI header with the subject, a job card with title, company and a link to the listing, the message, a CV attached chip and the candidate's signature" width="520"></p>

- 🟣 **Header** with the subject of the application
- 🗂 **Job card**: title, company and a **Ver la oferta →** link to the listing
- 📎 **CV chip** when your CV is attached
- ✍️ **Signature** with your name and a clickable email
- 🟡 **PRUEBA banner** on test emails sent to yourself, so a test is never confused with a real application
- 🛡 Everything you type is escaped, so a job title or message can't inject HTML

## ✉ Sending applications (Gmail)

1. Turn on 2-Step Verification for your Google account and create an **app password** at https://myaccount.google.com/apppasswords. Your normal Gmail password is refused (error `534`).
2. In n8n open **Credentials → JobPilot Gmail SMTP**: user = your Gmail address, password = the app password (`smtp.gmail.com`, port `465`, SSL are preset).
3. In the dashboard, set **Your email** to that same Gmail address and use **Send test to myself** first.

When a listing contains an email (including disguised ones like `jobs [at] acme [dot] io`), **Apply** sends to that address. Otherwise the button becomes **Open company application page**. You always confirm before anything is sent.

## 📊 Google Sheets tracker

Every application you make is added as a row to your own Google Sheet:

| Date | Job title | Company | Source | Applied via | Sent to / page | Match % | Status | Job link |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2026-12-11 10:30 | Angular developer | Hays | LinkedIn | Website | https://linkedin.com/jobs/… | 50% | Application page opened | https://linkedin.com/jobs/… |

**One-time setup (about 10 minutes):**

1. **Create the sheet.** In Google Sheets, create a spreadsheet, rename the first tab to **`Applications`**, and paste this header row into row 1:
   ```text
   Date	Job title	Company	Source	Applied via	Sent to / page	Match %	Status	Job link
   ```
2. **Create a Google Cloud OAuth client.** At https://console.cloud.google.com, create a project, enable the **Google Sheets API** and the **Google Drive API**, and set up the **OAuth consent screen** (External, and add your Gmail as a **test user**). Under **Credentials → Create credentials → OAuth client ID**, choose **Web application** and add this authorized redirect URI:
   ```text
   http://localhost:5678/rest/oauth2-credential/callback
   ```
3. **Connect n8n.** In n8n (http://localhost:5678) create a **Google Sheets OAuth2 API** credential, paste the Client ID and Client Secret, and click **Sign in with Google**.
4. **Point the workflow at your sheet.** Open **JobPilot AI - Log Application**, then the **Append to Google Sheet** node: select the credential and replace `PASTE_YOUR_GOOGLE_SHEET_URL_HERE` with your sheet's URL. Save, then **Publish**. n8n refuses to publish until the credential is set.
5. **Apply to a job** from the dashboard. A *"Saved to your Google Sheet"* notice confirms the row.

> ⚠️ While your Google app is in **Testing** mode, Google expires the sign-in after **7 days**. If rows stop appearing, open the credential in n8n and click **Sign in with Google** again.

## ⚡ Performance notes

- **The first AI request is slow** while Ollama loads the model. On an 8 GB laptop, give Docker's WSL2 VM a fixed share in `%UserProfile%\.wslconfig` (for example `memory=4GB`, `swap=4GB`), then `wsl --shutdown` and restart Docker Desktop.
- **CPU-only inference takes time.** The repo uses `llama3.2:1b` because the 3B model can need several minutes per answer without a GPU. With a GPU or 16 GB+ RAM, switch to `llama3.2:3b` in the `Prepare Prompt` node. The dashboard shows a live timer while it works.
- **Timeouts are 600 s** in both `web/nginx.conf` (`proxy_read_timeout`) and the `Ollama Generate` node. A timeout looks like "no response", but it only means the clock is too short for the hardware.
- **A search takes ~5–20 s** because it queries every source.

## 🔌 API / webhook contracts

All are **POST** endpoints, reached through nginx:

| Endpoint | Body | Response |
| --- | --- | --- |
| `/webhook/jobpilot-search` | `{ "keyword": "angular" }` | `{ "keyword", "jobs": [{ id, title, company_name, candidate_required_location, url, category, tags[], description, posted, source }], "sources": [{ name, ok, fetched, matched }] }` |
| `/webhook/jobpilot-match` | `{ "skills": "C#, .NET", "jobTitle": "...", "jobDescription": "..." }` | `{ "analysis": "Score: …/100\nMatching skills: …\nMissing or unconfirmed: …\nExplanation: …" }` |
| `/webhook/jobpilot-send` | `{ "confirmed": true, "from", "fromName", "to", "subject", "body", "cv": { "name", "mimeType", "base64" } \| null }` | `{ "sent": true, "to", "at" }` or HTTP 400 `{ "sent": false, "error" }` |
| `/webhook/jobpilot-log` | `{ "via": "email" \| "website", "target", "jobTitle", "company", "source", "matchPct", "jobUrl" }` | `{ "logged": true, "at" }` or HTTP 400 `{ "logged": false, "error" }` |

The AI score is a **heuristic, not a hiring probability**.

## 🔒 Security and privacy

- Docker ports are bound to `127.0.0.1`: this is a local setup, not a public deployment.
- The webhooks have **no authentication**. Don't expose them to the internet without access control, rate limiting and HTTPS.
- Your **CV stays in the browser's `localStorage`** (max 2 MB). It's read in the browser (pdf.js / JSZip from cdnjs) and leaves the machine only attached to an email you confirm.
- **No automatic sending.** Every email needs a click plus a confirmation showing sender, recipient, subject and attachment, and the workflow rejects any request without `confirmed: true`.
- Job searches send only your keyword (or skill tags) to the job sources.
- API keys and passwords live only in n8n's encrypted credential store. Never commit credentials, real CVs or exported n8n credentials.

## 🛠 Troubleshooting

| Symptom | Check |
| --- | --- |
| *Search failed* / webhook `404` | Import **and activate** the workflows ([Quick start](#-quick-start), step 4) |
| A source shows *not available* | That API is down or rate-limited; the others still work |
| JSearch: *"You are not subscribed to this API"* | The key belongs to a RapidAPI app without a JSearch subscription. Copy the key of the subscribed app |
| JSearch: *"Endpoint '/search' does not exist"* | Use `https://jsearch.p.rapidapi.com/search-v2` in the **JSearch API** node |
| No jobs under **✉ Apply by email** | Most listings only have a website link. Try broad keywords: `angular`, `react developer`, `software engineer`, `python developer` |
| Few LinkedIn / Indeed results in a skills search | Google for Jobs wants *all* skills at once: use 2–3 skill tags or a single keyword |
| "Analyze with AI" never answers | See [Performance notes](#-performance-notes) |
| `534 Application-specific password required` | Use a Gmail **app password** |
| Email "sent" but not received | Check the recipient's spam folder and your Gmail **Sent** folder |
| *"Applied, but not saved to Google Sheet"* | Workflow 04 isn't published, the sheet URL is still the placeholder, or the Google sign-in expired (7 days in Testing mode) |
| Forgot the n8n login | Double-click `reset-n8n-login.bat` (or `docker compose exec n8n n8n user-management:reset`) |
| Windows freezes / containers get killed | Lower `memory=` in `.wslconfig` |

## 📁 Repository structure

```text
JobPilotAI/
├── README.md
├── docker-compose.yml
├── start-jobpilot.bat             # one-click start (Windows)
├── reset-n8n-login.bat            # reset the n8n owner login
├── web/
│   ├── index.html                 # dashboard (4 screens) and all browser logic
│   ├── logo.svg                   # app logo and favicon
│   └── nginx.conf                 # static files + reverse proxy /webhook/ → n8n
├── n8n/
│   ├── 01-job-search.json         # multi-source search workflow
│   ├── 02-ai-matching.json        # local AI workflow
│   ├── 03-send-application.json   # designed HTML email with CV attachment, after review
│   ├── 04-log-application.json    # Google Sheets application tracker
│   └── build_workflows.py         # original generator (out of date; edit the JSON instead)
└── docs/
    ├── images/                    # logo, banner, screenshots, workflow diagrams, email preview
    ├── render_workflows.py        # draws docs/images/workflow-*.svg from n8n/*.json
    ├── FUNCTIONAL_SPECIFICATION.md
    ├── SETUP_GUIDE.md
    ├── TECHNICAL_ARCHITECTURE.md
    ├── GOOGLE_INTEGRATIONS.md
    └── TEST_PLAN.md
```

## 📋 Project status

**A working prototype, tested end to end:** the stack boots, all four workflows run once activated, a search returns up to 150 jobs from six sources (including LinkedIn and Indeed through JSearch), the local model returns structured analyses, applications are delivered through Gmail as designed HTML emails with the CV attached, and every application is logged in Google Sheets.

**Next steps:** machine-readable AI output, authentication, and a hosted demo.

## 🎓 Academic deliverables

UCA's n8n assignment asks for **at least one AI service, three external non-AI services, a human interaction point, responsible use, a sticky note with project and author, exported JSON, and a 4–6 minute video**. JobPilot AI covers:

- **AI service:** local Llama 3.2 through Ollama.
- **External non-AI services:** five public job-board APIs, JSearch (RapidAPI), Gmail (SMTP) and Google Sheets.
- **Human interaction:** the dashboard, with review and confirmation before every send.
- **Responsible use:** no scraping of sites that forbid it, local AI, CV kept in the browser, explicit consent before sending.
- **Sticky notes:** one in every workflow, with the project name and the author, **Anass Lamaalam**.
- **Exported JSON:** the four files in `n8n/`.
- **Video:** 🎬 _add your YouTube link here_

See the [Functional Specification](docs/FUNCTIONAL_SPECIFICATION.md), [Test Plan](docs/TEST_PLAN.md) and [Setup Guide](docs/SETUP_GUIDE.md).

## License

No license file is included yet. Add one (for example MIT) before others reuse the code.

<div align="center">

**JobPilot AI** · Máster UCA · Interacción y Experiencia del Usuario

<sub>Made with ❤️, n8n, Ollama and a lot of job listings · by <b>Anass Lamaalam</b></sub>

</div>
