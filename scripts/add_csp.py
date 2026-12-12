#!/usr/bin/env python3
"""Add or refresh a strict Content-Security-Policy in index.html.

The app is one HTML file with one inline <script>. The policy allows only that
exact script (by SHA-256 hash), embedded fonts, the step screenshots in img/, and network calls to HTTPS
AI providers or a local model on this computer. Run it after editing index.html:

    python3 scripts/add_csp.py
"""
import base64, hashlib, pathlib, re

page = pathlib.Path(__file__).resolve().parent.parent / "index.html"
html = page.read_text(encoding="utf-8")
html = re.sub(r'<meta http-equiv="Content-Security-Policy"[^>]*>\n?', "", html)

scripts = re.findall(r"<script>(.*?)</script>", html, re.S)
hashes = " ".join(
    "'sha256-%s'" % base64.b64encode(hashlib.sha256(s.encode("utf-8")).digest()).decode()
    for s in scripts
)
policy = "; ".join([
    "default-src 'none'",
    f"script-src {hashes}",
    "style-src 'unsafe-inline'",
    "font-src data:",
    "img-src 'self' file: data: blob:",
    "connect-src https: http://localhost:* http://127.0.0.1:*",
    "base-uri 'none'",
    "form-action 'none'",
    "object-src 'none'",
])
meta = f'<meta http-equiv="Content-Security-Policy" content="{policy}">\n'
html = html.replace('<meta charset="utf-8">\n', '<meta charset="utf-8">\n' + meta, 1)
page.write_text(html, encoding="utf-8")
print(f"CSP updated with {len(scripts)} script hash(es)")
