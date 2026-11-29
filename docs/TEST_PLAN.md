# Test Plan — JobPilot AI

This is a manual test checklist. **No live integration tests have been claimed or recorded by this document.**

| ID | Scenario | Steps | Expected result |
| --- | --- | --- | --- |
| T01 | Containers start | `docker compose up -d` then `docker compose ps` | n8n, Ollama and web running |
| T02 | Local AI available | `docker compose exec ollama ollama list` | `llama3.2:3b` listed after pull |
| T03 | Normal job search | Search `dotnet` | Job cards or a valid empty result if API has none |
| T04 | Empty search | Clear keyword, click Search | Browser displays `Enter a keyword.` |
| T05 | No matching jobs | Search improbable term | No-results message |
| T06 | Job details | Click Original listing | Opens external source link |
| T07 | AI matching | Select job, click Analyze | Analysis text returned by local Ollama |
| T08 | Missing skills | Clear skills, analyze a job | Workflow rejects request; browser shows error |
| T09 | Ollama unavailable | Stop Ollama temporarily, analyze | Visible error; no false success |
| T10 | Draft copy | Select job, edit draft, click Copy | Draft copied when clipboard permission allows |
| T11 | Webhook inactive | Deactivate a workflow, submit request | Error indicating missing/disabled endpoint |
| T12 | Google Sheets (future) | Configure OAuth, append test row | Test row visible in sheet |
| T13 | Gmail (future) | Configure OAuth, create test draft | Draft visible in own Gmail; nothing sent |

## Suggested 4–6 minute UCA demonstration

- **0:00–0:45:** Show your face, introduce the problem and JobPilot AI.
- **0:45–1:30:** Explain the UI, Docker, n8n, Ollama and planned/existing external services accurately.
- **1:30–3:15:** Show normal search and AI analysis, empty keyword and no-result case.
- **3:15–4:30:** Explain both workflow JSONs, sticky notes, model configuration and privacy safeguards. Demonstrate Sheets/Gmail only if integrated.
- **4:30–5:00:** State limitations and conclude.

**Academic requirement reminder:** The final assignment needs one AI service, three *actually integrated* non-AI external services, human interaction, responsible use, a sticky note with the project/author, an exported workflow JSON and an accessible 4–6 minute video.
