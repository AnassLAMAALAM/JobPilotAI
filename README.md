# JobPilot AI

**Local-first job discovery and AI-assisted CV matching** | UCA academic prototype

JobPilot AI helps a job seeker discover publicly listed remote vacancies, compare a selected job description with a skills profile using a local language model, and prepare a reviewable application email. The starter uses **n8n + Ollama (Llama 3.2 3B) + a static web dashboard**, orchestrated with Docker Compose. No ASP.NET backend or paid AI API is required.

> **Project status:** Prototype. Job search, AI matching and copyable draft UI are implemented in source code but require Docker startup, model download and n8n workflow import/activation. Gmail and Google Sheets are **not yet integrated into the workflow**. There is no automatic CV upload or sending.

## Features

| Feature | Status |
| --- | --- |
| Search public Remotive jobs by keyword | Implemented; needs live API access |
| View job title, company, location and original listing | Implemented |
| Compare skills with a job using local Llama 3.2 | Implemented; needs Ollama model and n8n workflow |
| Generate a basic editable application email template | Implemented in browser; not AI-generated |
| Copy an application draft | Implemented |
| Google Sheets job tracking | Planned; manual integration required |
| Gmail draft creation | Planned; manual OAuth and node setup required |
| CV upload, storage and automatic sending | Not implemented |
| Multi-user accounts / public deployment security | Not implemented |

## Architecture

```text
Browser (http://localhost:8080)
   | POST /webhook/jobpilot-search     | POST /webhook/jobpilot-match
   v                                   v
nginx reverse proxy ----------------> n8n (http://n8n:5678)
                                        |                  |
                                        v                  v
                                   Remotive API       Ollama API
                                                    (llama3.2:3b)

Planned: n8n -> Google Sheets; n8n -> Gmail draft after review.
```

The frontend is plain HTML/CSS/JavaScript in this version, **not Angular**. n8n acts as a lightweight backend via webhooks. Ollama runs locally inside Docker.

## Prerequisites

- Windows with Docker Desktop (Linux containers + WSL 2), or Linux with Docker Engine and Compose plugin.
- Approximately 16 GB of RAM recommended for running the stack comfortably.
- Several GB of free disk space for container images and the model.
- Internet access for the first image/model downloads and public job searches.
- Ports `5678` and `8080` available on the host.

## Quick start

1. Download/extract this repository, then open its **root folder** in VS Code, Cursor or another editor.
2. Start Docker Desktop (or the Docker Engine on Linux).
3. Open a terminal in the folder containing `docker-compose.yml`.
4. Run:

   ```bash
   docker compose up -d
   docker compose ps
   docker compose exec ollama ollama pull llama3.2:3b
   docker compose exec ollama ollama list
   ```

5. Open **http://localhost:5678**, create your n8n owner account and import the two JSON workflows:
   - `n8n/01-job-search.json`
   - `n8n/02-ai-matching.json`
6. Save and **activate/publish** both workflows (the dashboard uses production webhooks).
7. Open **http://localhost:8080**. Search `dotnet`, click **Analyze this job**, and review the result.

> n8n versions can label the workflow control **Activate** or **Publish**. A 404 webhook response often means the workflow is not active or its path differs.

### Stop and restart

```bash
docker compose down       # stops containers; retains data volumes
docker compose up -d      # starts again
docker compose logs --tail=80 n8n
```

**Do not use `docker compose down -v`** unless you deliberately want to delete persistent n8n data and Ollama models.

## Repository structure

```text
JobPilotAI/
├── README.md
├── docker-compose.yml
├── .gitignore
├── web/
│   ├── index.html             # responsive dashboard and browser logic
│   └── nginx.conf             # reverse-proxy /webhook/ to n8n
├── n8n/
│   ├── 01-job-search.json     # search workflow
│   ├── 02-ai-matching.json    # local AI workflow
│   └── build_workflows.py     # workflow generator/source utility
└── docs/
    ├── FUNCTIONAL_SPECIFICATION.md
    ├── SETUP_GUIDE.md
    ├── TECHNICAL_ARCHITECTURE.md
    ├── GOOGLE_INTEGRATIONS.md
    └── TEST_PLAN.md
```

## API/webhook contracts

The frontend calls the following **POST** endpoints via nginx:

- `/webhook/jobpilot-search` body: `{ "keyword": "dotnet" }`; returns `{ "jobs": [...] }`.
- `/webhook/jobpilot-match` body: `{ "skills": "C#, .NET", "jobTitle": "...", "jobDescription": "..." }`; returns `{ "analysis": "..." }`.

The AI analysis is free-form text. Any match percentage is a **heuristic, not a hiring probability**. See [Technical Architecture](docs/TECHNICAL_ARCHITECTURE.md).

## Google Sheets and Gmail

Google OAuth requires configuring the APIs and credentials in your own Google Cloud project. No Google secrets are bundled in this repository. Read [Google Integrations](docs/GOOGLE_INTEGRATIONS.md). These features are **not yet connected** in the included n8n workflows.

## Security and privacy

- Docker ports are bound to `127.0.0.1`; this is intended for local development.
- The starter webhooks have **no authentication**. Do **not** expose this version directly to the internet or deploy it publicly on AWS without access controls, request validation, rate limiting and HTTPS.
- Do not commit credentials, private CVs, OAuth client secrets or exported n8n credentials.
- Use fictional/sanitized candidate information for university demos.
- No automatic job applications or CV sending. Always review the exact recipient, message and attachment before any future sending feature.
- Remotive jobs belong to their original publishers. Link to original postings, credit the source and respect API usage limits.

## Troubleshooting

| Symptom | Check |
| --- | --- |
| `docker` not found | Install/start Docker Desktop and reopen terminal |
| n8n does not open | `docker compose ps`; `docker compose logs --tail=80 n8n` |
| Dashboard returns 404 for webhook | Import and activate/publish the corresponding workflow |
| AI model not found | `docker compose exec ollama ollama pull llama3.2:3b` |
| Ollama unreachable | Ensure Ollama is running; workflow URL is `http://ollama:11434` inside Docker |
| No job results | Try another keyword, check Remotive availability and usage limits |
| OAuth fails | Use exact n8n callback URL and confirm Google test-user settings |

## Academic deliverables

UCA's n8n assignment requires **at least one AI service, three external non-AI services, a human interaction point, responsible use, a sticky note with project and author, exported JSON, and a 4–6 minute video**. The starter includes local AI, a public job API, a web interaction and sticky notes. **Google Sheets and Gmail still need to be implemented and demonstrated** to reach the three-external-services requirement.

See [Functional Specification](docs/FUNCTIONAL_SPECIFICATION.md), [Test Plan](docs/TEST_PLAN.md) and [Setup Guide](docs/SETUP_GUIDE.md).

## License

No license file is supplied. Add an appropriate license after reviewing third-party dependencies and your intended use before inviting external contributions.
