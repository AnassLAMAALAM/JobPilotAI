# Setup and Run Guide

## A. Local Windows setup (recommended)

1. Install Docker Desktop and enable WSL 2 / Linux containers.
2. Extract the repository ZIP and open its root folder in VS Code, Cursor or another editor.
3. Start Docker Desktop and wait for its engine to become ready.
4. In the editor terminal, run:

   ```powershell
   docker --version
   docker compose version
   docker compose up -d
   docker compose ps
   ```

5. Download the local AI model (once):

   ```powershell
   docker compose exec ollama ollama pull llama3.2:3b
   docker compose exec ollama ollama list
   ```

6. Optional standalone model test:

   ```powershell
   docker compose exec ollama ollama run llama3.2:3b
   ```

   Ask it to compare C#, .NET and Docker with a job requiring C#, .NET and Kubernetes. Enter `/bye` to exit.

7. Visit `http://localhost:5678` and complete the n8n first-run owner setup.
8. Create/import workflow from file `n8n/01-job-search.json`. Save and activate/publish.
9. Repeat for `n8n/02-ai-matching.json`. Save and activate/publish.
10. Open `http://localhost:8080`, search `dotnet`, and click **Analyze this job**.

**Expected:** A list of publicly available vacancies, followed by a local AI analysis. The exact results vary by date and API availability.

## B. Troubleshooting commands

```bash
docker compose ps
docker compose logs --tail=80 n8n
docker compose logs --tail=80 ollama
docker compose logs --tail=80 web
docker compose exec ollama ollama list
```

If a webhook returns 404, verify the workflow is active and the path matches `jobpilot-search` or `jobpilot-match`. If the model is missing, pull `llama3.2:3b`. If you change a workflow, save and republish it where required.

## C. Stop, restart and data retention

```bash
docker compose down
docker compose up -d
```

Docker named volumes preserve n8n configuration and Ollama models across normal container restarts. Avoid `docker compose down -v` unless you intend to delete these volumes.

## D. AWS EC2 note

Do **not** deploy this exact starter publicly without hardening it. The ports are bound to localhost, the dashboard has no login, and the webhooks are unauthenticated. A small free-tier VM may not have enough RAM to run Ollama 3B. Verify the EC2 instance size, costs, disk and public-IP charges before attempting cloud deployment. A future deployment needs HTTPS, authentication, rate limiting, secret management and backup policies.

## E. Google integrations

See `GOOGLE_INTEGRATIONS.md`. The current workflows do not include Gmail or Google Sheets nodes. Configure those separately, and test with your own account before adding any employer-related action.
