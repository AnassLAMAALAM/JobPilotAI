# Technical Architecture

## Components

| Component | Runtime | Responsibility |
| --- | --- | --- |
| Web UI | nginx serving `web/index.html` | Input forms, job cards, AI analysis and editable draft |
| Reverse proxy | `web/nginx.conf` | Routes `/webhook/` to n8n |
| n8n | Community Edition container | Workflow execution and request/response orchestration |
| Ollama | Container with `llama3.2:3b` | Local text generation |
| Remotive API | External HTTP service | Public remote job listings |
| Google Sheets / Gmail | Not integrated | Future job logging and email drafts |

## Data flows

**Search:** Browser POST `/webhook/jobpilot-search` -> nginx -> n8n Webhook -> keyword validation -> Remotive GET `https://remotive.com/api/remote-jobs` with `search` and `limit=10` -> format fields -> JSON response -> browser renders up to eight cards.

**Matching:** Browser POST `/webhook/jobpilot-match` -> nginx -> n8n Webhook -> prompt builder -> Ollama POST `http://ollama:11434/api/generate` with `model=llama3.2:3b`, `stream=false` -> format `response` as `analysis` -> browser renders text.

**Draft:** Browser generates an editable email template locally from selected job and skills. No network request or email send occurs for this step.

## API examples

```http
POST /webhook/jobpilot-search
Content-Type: application/json

{"keyword":"dotnet"}
```

Example response shape (illustrative, not live data):

```json
{"jobs":[{"id":1,"title":"Backend Developer","company_name":"Example","candidate_required_location":"Remote","url":"https://example.com/job","description":"..."}]}
```

```http
POST /webhook/jobpilot-match
Content-Type: application/json

{"skills":"C#, .NET, Docker","jobTitle":"Backend Developer","jobDescription":"Requires .NET, Docker, Kubernetes"}
```

Response shape:

```json
{"analysis":"Free-form AI explanation; exact text varies."}
```

## Persistence and deployment

Docker named volumes: `n8n_data` for n8n state and `ollama_data` for models. Dashboard is served directly from the `web` folder as a read-only mount. Ports `5678`, `11434` and `8080` are bound to the host loopback interface.

## Known technical limitations

- n8n webhook errors currently do not all return user-friendly structured error objects.
- No auth, rate limiting, CSRF strategy or multi-user isolation: **local-only demo**.
- AI output is unstructured; a score is not calibrated.
- Job API may be rate-limited and may not provide the requested geographic coverage.
- Model inference on CPU can be slow, especially on small AWS VMs.
- Google services and employer submissions are not implemented in the starter.
