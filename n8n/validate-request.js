const b = $input.first().json.body || {};
const EMAIL = /^[^\s@<>,;"]+@[^\s@<>,;"]+\.[a-zA-Z]{2,}$/;
const fail = error => [{ json: { ok: false, error } }];
if (b.confirmed !== true) return fail('Sending must be confirmed by the user.');
const from = String(b.from || '').trim(), to = String(b.to || '').trim();
if (!EMAIL.test(from)) return fail('Sender email is invalid. Set your email in the CV card.');
if (!EMAIL.test(to)) return fail('Recipient email is invalid.');
const fromName = String(b.fromName || '').replace(/[\r\n<>"]/g, '').trim().slice(0, 80);
const subject = String(b.subject || '').replace(/[\r\n]+/g, ' ').trim().slice(0, 200);
const body = String(b.body || '').trim().slice(0, 8000);
if (!subject || !body) return fail('Subject and message are required.');

// ---- Diseño del correo (HTML con estilos en línea, compatible con Gmail y Outlook) ----
const esc = s => String(s == null ? '' : s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
const job = b.job || {};
const jobTitle = esc(String(job.title || '').slice(0, 160));
const company = esc(String(job.company || '').slice(0, 120));
const jobUrl = /^https?:\/\//i.test(String(job.url || '')) ? esc(String(job.url).slice(0, 500)) : '';
const isTest = b.test === true;
const name = esc(fromName || from);
const paragraphs = body.split(/\n\s*\n/).map(p => '<p style="margin:0 0 16px;font-size:15px;line-height:1.65;color:#334155">' + esc(p).replace(/\n/g, '<br>') + '</p>').join('');

const item = { json: { ok: true, from: fromName ? `${fromName} <${from}>` : from, to, subject, body, cvName: '' } };
const cv = b.cv;
if (cv) {
  const MIME = { pdf: 'application/pdf', docx: 'application/vnd.openxmlformats-officedocument.wordprocessingml.document', doc: 'application/msword', txt: 'text/plain' };
  const cvFile = String(cv.name || 'cv').replace(/[^\w.\- ]/g, '_').slice(0, 100);
  const ext = (cvFile.split('.').pop() || '').toLowerCase();
  const data = String(cv.base64 || '');
  if (!MIME[ext]) return fail('CV must be a PDF, DOCX, DOC or TXT file.');
  if (!data || data.length > 3000000 || !/^[A-Za-z0-9+/=]+$/.test(data)) return fail('CV file is missing, too large (max 2 MB) or corrupted.');
  item.binary = { cv: { data, mimeType: MIME[ext], fileName: cvFile, fileExtension: ext } };
  item.json.cvName = cvFile;
}

const testBanner = isTest ? '<tr><td style="background:#fef3c7;color:#92400e;font-size:13px;font-weight:600;text-align:center;padding:10px 24px">PRUEBA · Este correo es una prueba enviada a ti mismo desde JobPilot AI</td></tr>' : '';
const jobCard = jobTitle ? '<table role="presentation" width="100%" cellspacing="0" cellpadding="0" style="margin:0 0 24px;border:1px solid #e2e8f0;border-radius:12px;background:#f8fafc"><tr><td style="padding:16px 20px"><div style="font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:#6366f1;font-weight:700;margin-bottom:6px">Candidatura para</div><div style="font-size:18px;font-weight:700;color:#0f172a">' + jobTitle + '</div>' + (company ? '<div style="font-size:14px;color:#475569;margin-top:4px">' + company + '</div>' : '') + (jobUrl ? '<div style="margin-top:10px"><a href="' + jobUrl + '" style="font-size:13px;color:#4f46e5;text-decoration:none;font-weight:600">Ver la oferta &rarr;</a></div>' : '') + '</td></tr></table>' : '';
const cvChip = item.json.cvName ? '<table role="presentation" cellspacing="0" cellpadding="0" style="margin:8px 0 24px"><tr><td style="background:#eef2ff;border-radius:999px;padding:8px 16px;font-size:13px;color:#3730a3;font-weight:600">&#128206; CV adjunto: ' + esc(item.json.cvName) + '</td></tr></table>' : '';

item.json.html = '<!DOCTYPE html><html><body style="margin:0;padding:0;background:#eef1f7">' +
  '<table role="presentation" width="100%" cellspacing="0" cellpadding="0" style="background:#eef1f7;padding:32px 12px"><tr><td align="center">' +
  '<table role="presentation" width="600" cellspacing="0" cellpadding="0" style="width:100%;max-width:600px;background:#ffffff;border-radius:16px;overflow:hidden;font-family:Segoe UI,Helvetica,Arial,sans-serif;box-shadow:0 4px 24px rgba(15,23,42,.08)">' +
  testBanner +
  '<tr><td style="background:#4f46e5;background-image:linear-gradient(135deg,#4f46e5,#7c3aed);padding:28px 32px">' +
  '<div style="font-size:13px;color:#c7d2fe;font-weight:600;letter-spacing:.06em">&#9992; JOBPILOT AI</div>' +
  '<div style="font-size:24px;line-height:1.3;color:#ffffff;font-weight:700;margin-top:8px">' + esc(subject) + '</div>' +
  '</td></tr>' +
  '<tr><td style="padding:32px">' + jobCard + paragraphs + cvChip +
  '<table role="presentation" width="100%" cellspacing="0" cellpadding="0" style="border-top:1px solid #e2e8f0"><tr><td style="padding-top:20px">' +
  '<div style="font-size:16px;font-weight:700;color:#0f172a">' + name + '</div>' +
  '<div style="font-size:14px;margin-top:4px"><a href="mailto:' + esc(from) + '" style="color:#4f46e5;text-decoration:none">' + esc(from) + '</a></div>' +
  '</td></tr></table></td></tr>' +
  '<tr><td style="background:#f8fafc;padding:16px 32px;font-size:12px;line-height:1.5;color:#94a3b8;text-align:center">Enviado con JobPilot AI. El candidato revisó y confirmó este mensaje antes de enviarlo.</td></tr>' +
  '</table></td></tr></table></body></html>';

return [item];
