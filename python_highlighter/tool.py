"""Python 语法高亮器（powerfulMARK 扩展，自包含）。"""
import html
import re

_CSS = """<style>.hl{background:#f6f8fa;border:1px solid #e1e4e8;border-radius:8px;padding:12px 14px;overflow:auto;white-space:pre-wrap;word-break:break-word;font:13px/1.55 Consolas,"Cascadia Code",monospace}
.t-comment{color:#6a737d;font-style:italic}.t-string{color:#032f62}.t-keyword{color:#d73a49;font-weight:600}.t-number{color:#005cc5}.t-builtin{color:#e36209}.t-decorator{color:#6f42c1}</style>"""

_STR = r'''[rRbBuUfF]{0,2}(?:"""[\s\S]*?"""|\'\'\'[\s\S]*?\'\'\'|"(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*')'''

RULES = [
    ("comment", re.compile(r"#[^\n]*")),
    ("string", re.compile(_STR)),
    ("decorator", re.compile(r"@[A-Za-z_]\w*")),
    ("number", re.compile(r"\b0[xXbBoO][0-9A-Fa-f_]+\b|\b\d[\d_]*(?:\.\d[\d_]*)?(?:[eE][+-]?\d+)?[jJ]?\b")),
    ("keyword", re.compile(r"\b(?:and|as|assert|async|await|break|class|continue|def|del|elif|else|except|False|finally|for|from|global|if|import|in|is|lambda|None|nonlocal|not|or|pass|raise|return|True|try|while|with|yield|match|case)\b")),
    ("builtin", re.compile(r"\b(?:print|len|range|str|int|float|list|dict|set|tuple|bool|bytes|open|super|self|cls|classmethod|staticmethod|property|enumerate|zip|map|filter|sum|min|max|abs|round|isinstance|issubclass|type|object|Exception|ValueError|RuntimeError|KeyError|TypeError)\b")),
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
