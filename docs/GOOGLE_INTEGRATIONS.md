# Google Sheets and Gmail Integration Guide (Not Yet Implemented)

These are **manual setup steps for the next project phase**. The included JSON workflows do not yet contain Google Sheets or Gmail nodes.

## 1. Google Cloud

1. Create/select a Google Cloud project, e.g. `JobPilot-AI`.
2. Enable **Google Sheets API**, **Google Drive API** (if required for document selection) and **Gmail API**.
3. Configure Google Auth Platform consent/branding and audience. For an external app in testing, add the Google account that will authorize access as a test user.
4. Create an OAuth client of type **Web application**.
5. In n8n, start creating a Google Sheets OAuth2 credential and **copy the redirect URI displayed by n8n** into Google Cloud's authorized redirect URIs. For local n8n it is commonly `http://localhost:5678/rest/oauth2-credential/callback`.
6. Enter Client ID and Client Secret into n8n's credential UI; authorize via Google. Do not commit or share the secret.
7. Create a separate Gmail OAuth2 credential and authorize the appropriate permissions. Google may require consent again and test-mode tokens can expire.

If hosting on AWS, use a properly secured HTTPS callback domain; do not assume the localhost callback works for a public AWS URL.

## 2. Google Sheets data model

Create a sheet named `JobPilot_Jobs` with first-row headers:

```csv
JobID,JobTitle,Company,Location,MatchScore,JobURL,Status
```

Add a **Google Sheets → Append Row** node downstream of job matching. Map values from upstream data. Since the current AI response is free-form text, a reliable numeric `MatchScore` requires a new structured-output/parsing step; do not pretend it is available as a field yet. Add a lookup/deduplication step by JobID or JobURL before appending.

## 3. Gmail drafts

Add a **Gmail → Draft → Create** node after an explicit review step. Use your own email as the recipient for testing. If you later attach a CV, configure the binary attachment from a secure storage node; creating a draft alone does not attach a file.

Never automatically send to an employer. If sending is added later, require the user to confirm the exact job, recipient, message, attachment and send action, and record the result.

## 4. Privacy and scope

Use minimal Google OAuth scopes and keep credentials in n8n's credential store. Avoid logging private CV content or tokens. Google Sheets and Gmail each count as external non-AI services only **after actual nodes are connected and demonstrated**.
