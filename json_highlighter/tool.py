"""JSON 高亮器（powerfulMARK 扩展，自包含）。"""
import html
import re

_CSS = """<style>.hl{background:#f6f8fa;border:1px solid #e1e4e8;border-radius:8px;padding:12px 14px;overflow:auto;white-space:pre-wrap;word-break:break-word;font:13px/1.55 Consolas,monospace}
.t-key{color:#22863a;font-weight:600}.t-string{color:#032f62}.t-number,.t-literal{color:#005cc5}.t-punct{color:#586069}</style>"""

RULES = [
    ("key", re.compile(r'"(?:\\.|[^"\\])*"(?=\s*:)')),
    ("string", re.compile(r'"(?:\\.|[^"\\])*"')),
    ("number", re.compile(r"-?\b\d+(?:\.\d+)?(?:[eE][+-]?\d+)?\b")),
    ("literal", re.compile(r"\b(?:true|false|null)\b")),
    ("punct", re.compile(r"[{}\[\],:]")),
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
