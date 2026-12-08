"""Draw the n8n workflow JSON files as SVG images for the README.

Usage (from the repo root):  python docs/render_workflows.py
Reads n8n/0*.json and writes docs/images/workflow-<name>.svg, laid out like the n8n canvas
(same node positions and connections), so the pictures always match the real workflows.
"""
import json
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / 'docs' / 'images'
NODE = 92          # node square size
PAD = 70

STYLE = {  # type suffix -> (accent colour, glyph, caption)
    'webhook': ('#ff6d5a', '⚡', 'Webhook'),
    'code': ('#ff9922', '{ }', 'Code'),
    'httpRequest': ('#2f7cf6', '⇄', 'HTTP Request'),
    'if': ('#22a06b', '⑂', 'IF'),
    'emailSend': ('#d6336c', '✉', 'Send Email'),
    'respondToWebhook': ('#7c3aed', '↩', 'Respond'),
}


def render(path: Path) -> Path:
    wf = json.loads(path.read_text(encoding='utf-8'))
    nodes = [n for n in wf['nodes'] if not n['type'].endswith('stickyNote')]
    notes = [n for n in wf['nodes'] if n['type'].endswith('stickyNote')]
    pos = {n['name']: n['position'] for n in nodes}

    xs = [p[0] for p in pos.values()] + [n['position'][0] for n in notes] + [n['position'][0] + n['parameters'].get('width', 300) for n in notes]
    ys = [p[1] for p in pos.values()] + [n['position'][1] for n in notes]
    minx, miny = min(xs) - PAD, min(ys) - PAD - 30
    maxx = max(max(xs), max(p[0] for p in pos.values()) + NODE) + PAD
    maxy = max(p[1] for p in pos.values()) + NODE + 70 + PAD
    W, H = maxx - minx, maxy - miny
    tx = lambda x: x - minx
    ty = lambda y: y - miny

    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="Inter, Segoe UI, Arial, sans-serif">',
           '<defs><pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="1.5" cy="1.5" r="1.3" fill="#d4d9e4"/></pattern>'
           '<filter id="sh" x="-20%" y="-20%" width="140%" height="150%"><feDropShadow dx="0" dy="3" stdDeviation="4" flood-color="#0b1b34" flood-opacity=".12"/></filter>'
           '<marker id="arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="#9aa5b8"/></marker></defs>',
           f'<rect width="{W}" height="{H}" rx="18" fill="#f6f7fb"/><rect width="{W}" height="{H}" rx="18" fill="url(#dots)"/>',
           f'<text x="24" y="34" font-size="17" font-weight="700" fill="#0b1b34">{escape(wf["name"])}</text>',
           '<text x="24" y="54" font-size="12" fill="#6b7a93">n8n workflow · generated from ' + escape(path.name) + '</text>']

    for n in notes:  # sticky notes
        p, w, h = n['position'], n['parameters'].get('width', 300), n['parameters'].get('height', 160)
        raw = [l.lstrip('#').replace('**', '').strip() for l in n['parameters'].get('content', '').split('\n') if l.strip()]
        lines, per = [], int((w - 28) / 6.2)  # wrap each paragraph to the note width
        for k, para in enumerate(raw):
            cur = ''
            for word in para.split():
                if cur and len(cur) + 1 + len(word) > per:
                    lines.append((k == 0, cur)); cur = word
                else:
                    cur = (cur + ' ' + word).strip()
            lines.append((k == 0, cur))
        out.append(f'<rect x="{tx(p[0])}" y="{ty(p[1])}" width="{w}" height="{24 + 18 * len(lines)}" rx="10" fill="#fff8d6" stroke="#f1dd8a"/>')
        for i, (is_title, l) in enumerate(lines):
            out.append(f'<text x="{tx(p[0]) + 14}" y="{ty(p[1]) + 24 + 18 * i}" font-size="{13 if is_title else 11.5}" font-weight="{700 if is_title else 400}" fill="#5c4a00">{escape(l)}</text>')

    for src, conn in wf.get('connections', {}).items():  # connections
        for out_idx, targets in enumerate(conn.get('main', [])):
            for t in targets or []:
                a, b = pos[src], pos[t['node']]
                outs = len(conn['main'])
                y_off = NODE / 2 if outs == 1 else NODE * (out_idx + 1) / (outs + 1)
                x1, y1 = tx(a[0]) + NODE, ty(a[1]) + y_off
                x2, y2 = tx(b[0]) - 4, ty(b[1]) + NODE / 2
                dx = max(40, (x2 - x1) / 2)
                out.append(f'<path d="M{x1} {y1} C{x1 + dx} {y1} {x2 - dx} {y2} {x2} {y2}" fill="none" stroke="#9aa5b8" stroke-width="2" marker-end="url(#arr)"/>')
                if outs > 1:
                    node_type = next(n['type'] for n in nodes if n['name'] == src).split('.')[-1]
                    label = ('true', 'false')[out_idx] if node_type == 'if' else ('success', 'error')[out_idx]
                    colour = '#22a06b' if out_idx == 0 else '#d6336c'
                    out.append(f'<text x="{x1 + 8}" y="{y1 - 6}" font-size="11" font-weight="600" fill="{colour}">{label}</text>')

    for n in nodes:  # nodes
        x, y = tx(n['position'][0]), ty(n['position'][1])
        kind = n['type'].split('.')[-1]
        colour, glyph, caption = STYLE.get(kind, ('#64748b', '●', kind))
        out.append(f'<g filter="url(#sh)"><rect x="{x}" y="{y}" width="{NODE}" height="{NODE}" rx="16" fill="#fff" stroke="#e1e5ee" stroke-width="1.5"/></g>')
        out.append(f'<rect x="{x}" y="{y}" width="6" height="{NODE}" rx="3" fill="{colour}"/>')
        out.append(f'<circle cx="{x + NODE / 2 + 3}" cy="{y + NODE / 2}" r="24" fill="{colour}" fill-opacity=".12"/>')
        out.append(f'<text x="{x + NODE / 2 + 3}" y="{y + NODE / 2 + 7}" text-anchor="middle" font-size="20" font-weight="700" fill="{colour}">{escape(glyph)}</text>')
        out.append(f'<text x="{x + NODE / 2}" y="{y + NODE + 22}" text-anchor="middle" font-size="12.5" font-weight="600" fill="#0b1b34">{escape(n["name"])}</text>')
        out.append(f'<text x="{x + NODE / 2}" y="{y + NODE + 38}" text-anchor="middle" font-size="10.5" fill="#8794a8">{escape(caption)}</text>')
    out.append('</svg>')

    dest = OUT / f'workflow-{path.stem.split("-", 1)[1]}.svg'
    dest.write_text('\n'.join(out), encoding='utf-8')
    return dest


if __name__ == '__main__':
    OUT.mkdir(parents=True, exist_ok=True)
    for f in sorted((ROOT / 'n8n').glob('0*.json')):
        print('wrote', render(f).relative_to(ROOT))
