"""HTML/XML 高亮器（powerfulMARK 扩展，自包含）。"""
import html
import re

_CSS = """<style>.hl{background:#f6f8fa;border:1px solid #e1e4e8;border-radius:8px;padding:12px 14px;overflow:auto;white-space:pre-wrap;word-break:break-word;font:13px/1.55 Consolas,monospace}
.t-comment{color:#6a737d;font-style:italic}.t-tag{color:#22863a;font-weight:600}.t-attr{color:#6f42c1}.t-string{color:#032f62}.t-entity{color:#b31d28}</style>"""

RULES = [
    ("comment", re.compile(r"<!--[\s\S]*?-->")),
    ("tag", re.compile(r"</?[A-Za-z][\w:.-]*|/?>", re.I)),
    ("attr", re.compile(r"[A-Za-z_:][\w:.-]*(?=\s*=)")),
    ("string", re.compile(r'"[^"]*"|\'[^\']*\'')),
    ("entity", re.compile(r"&[A-Za-z#][A-Za-z0-9#]*;")),
]


def _scan(text, rules):
    out, raw, i = [], [], 0
    while i < len(text):
        for cls, rx in rules:
            m = rx.match(text, i)
            if m and m.end() > i:
                if raw:
                    out.append(html.escape("".join(raw)))
                    raw.clear()
                out.append(f'<span class="t-{cls}">{html.escape(m.group())}</span>')
                i = m.end()
                break
        else:
            raw.append(text[i])
            i += 1
    if raw:
        out.append(html.escape("".join(raw)))
    return "".join(out)


def render(content, args):
    return f'<pre class="hl"><code>{_scan(content, RULES)}</code></pre>{_CSS}'
