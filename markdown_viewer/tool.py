"""markdown_viewer：把 markdown 渲染成 HTML，内部围栏继续用自带高亮器。

powerfulMARK 扩展，自包含。演示外层 ````markdown_viewer 包内层 ```cpp 的场景。
"""
import html
import re

_CSS = """<style>.mv{line-height:1.65}.mv pre{background:#f6f8fa;border:1px solid #e1e4e8;border-radius:8px;padding:12px 14px;overflow:auto;white-space:pre-wrap;word-break:break-word;font:13px/1.55 Consolas,monospace}.mv h1,.mv h2,.mv h3{line-height:1.3}.mv code{font-family:Consolas,monospace;background:#f1f2f4;border-radius:4px;padding:1px 4px}.mv pre code{background:none;padding:0}.t-comment{color:#6a737d;font-style:italic}.t-string{color:#032f62}.t-keyword{color:#d73a49;font-weight:600}.t-number,.t-literal{color:#005cc5}.t-type,.t-builtin{color:#e36209}.t-key,.t-tag{color:#22863a;font-weight:600}.t-macro,.t-decorator,.t-attr{color:#6f42c1}</style>"""

_KEYWORD = r"\b(?:and|as|assert|async|await|break|case|catch|char|class|const|constexpr|continue|def|default|del|delete|do|double|elif|else|enum|except|explicit|export|extern|false|float|for|friend|from|global|goto|if|import|in|inline|int|is|lambda|long|mutable|namespace|new|None|noexcept|not|nullptr|operator|or|pass|private|protected|public|raise|return|short|signed|sizeof|static|struct|switch|template|this|throw|true|try|typedef|typename|union|unsigned|using|virtual|void|volatile|while|with|yield)\b"
_BUILTIN = r"\b(?:std|string|vector|cout|cin|endl|printf|self|cls|print|len|range|str|int|float|list|dict|set|tuple|bool|open|super|enumerate|zip|Exception)\b"
_STR = r'''[rRbBuUfF]{0,2}(?:"""[\s\S]*?"""|\'\'\'[\s\S]*?\'\'\'|"(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*')'''
_COMMON = [
    ("comment", re.compile(r"#(?![A-Za-z_])[^\n]*|//[^\n]*|/\*[\s\S]*?\*/")),
    ("string", re.compile(_STR)),
    ("decorator", re.compile(r"@[A-Za-z_]\w*|^[ \t]*#[ \t]*[A-Za-z_]\w*", re.M)),
    ("number", re.compile(r"\b0[xX][0-9A-Fa-f]+\b|\b\d[\d_]*(?:\.\d+)?(?:[eE][+-]?\d+)?[jJfFlLuU]*\b")),
    ("keyword", re.compile(_KEYWORD)),
    ("builtin", re.compile(_BUILTIN)),
]
_FENCE = re.compile(r"^[ \t]*(`{3,})([^`]*)$")
_HEAD = re.compile(r"^[ \t]{0,3}(#{1,6})[ \t]+(.*)$")
_LIST = re.compile(r"^[ \t]{0,3}[-*+][ \t]+(.*)$")


def _scan(text):
    out, raw, i = [], [], 0
    while i < len(text):
        for cls, rx in _COMMON:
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


def _inline(text):
    s = html.escape(text, quote=False)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<!\*)\*([^*\n]+?)\*(?!\*)", r"<em>\1</em>", s)
    return s


def render(content, args):
    lines = content.splitlines()
    out, i = [], 0
    while i < len(lines):
        line = lines[i]
        m = _FENCE.match(line)
        if m:
            marker, info = m.group(1), m.group(2).strip()
            body, i = [], i + 1
            while i < len(lines) and lines[i].strip() != marker:
                body.append(lines[i])
                i += 1
            i += 1
            lang = info.split()[0] if info.split() else ""
            cls = f' class="language-{html.escape(lang, quote=True)}"' if lang else ""
            out.append(f'<pre{cls}><code>{_scan(chr(10).join(body))}</code></pre>')
            continue
        h = _HEAD.match(line)
        if h:
            n = len(h.group(1))
            out.append(f"<h{n}>{_inline(h.group(2))}</h{n}>")
        else:
            li = _LIST.match(line)
            out.append(_inline(li.group(1)) if li else _inline(line))
        i += 1
    return f'<div class="mv">{"<br>".join(out)}</div>{_CSS}'
