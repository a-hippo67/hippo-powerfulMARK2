"""C/C++ 语法高亮器（powerfulMARK 扩展，自包含）。"""
import html
import re

_CSS = """<style>.hl{background:#f6f8fa;border:1px solid #e1e4e8;border-radius:8px;padding:12px 14px;overflow:auto;white-space:pre-wrap;word-break:break-word;font:13px/1.55 Consolas,"Cascadia Code",monospace}
.t-comment{color:#6a737d;font-style:italic}.t-string{color:#032f62}.t-keyword{color:#d73a49;font-weight:600}.t-number{color:#005cc5}.t-type{color:#e36209}.t-macro{color:#6f42c1}</style>"""

RULES = [
    ("comment", re.compile(r"//[^\n]*|/\*[\s\S]*?\*/")),
    ("string", re.compile(r'(?:u8|u|U|L)?"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\'')),
    ("macro", re.compile(r"^[ \t]*#[ \t]*[A-Za-z_]\w*", re.M)),
    ("number", re.compile(r"\b0[xX][0-9A-Fa-f]+\b|\b\d+(?:\.\d+)?(?:[eE][+-]?\d+)?[fFlLuU]*\b")),
    ("keyword", re.compile(r"\b(?:alignas|auto|bool|break|case|catch|char|class|const|constexpr|continue|decltype|default|delete|do|double|else|enum|explicit|export|extern|false|float|for|friend|goto|if|inline|int|long|mutable|namespace|new|noexcept|nullptr|operator|private|protected|public|register|return|short|signed|sizeof|static|struct|switch|template|this|throw|true|try|typedef|typename|union|unsigned|using|virtual|void|volatile|while)\b")),
    ("type", re.compile(r"\b(?:std|string|vector|map|set|pair|size_t|cout|cin|cerr|endl|printf|scanf|malloc|free|NULL|unique_ptr|shared_ptr)\b")),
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
