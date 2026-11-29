#!/usr/bin/env python3
"""Build the docs site: README.md and docs/*.md -> site/*.html.

Every APL code block gets a "جرّب" button that opens it in the web playground
(the code travels in the link's #fragment, so nothing is sent to a server).
Shell commands, JSON and snippets that need files, input or a local project
file get no button, because the browser can't run them.
Needs the `markdown` package: pip install markdown
"""
import base64, html, os, re, sys
import markdown

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "site")
PLAYGROUND = "https://ammarbasha2011.github.io/APL/playground/"

SHELL = re.compile(r"^\s*(git|عمار|python3?|pip|cd|\{|MYLIB|APL -)")
NEEDS_DEVICE = re.compile(r"(ادخل|input)\s*\(|(اكتب|اقرأ|اقرا)\s*\(|استورد\s+\"")

CSS = """
:root{--bg:#06110c;--card:#0a1a13;--ink:#e6f5ee;--dim:#8fb3a3;--acc:#3ddc97}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);
font:16px/1.8 system-ui,"Segoe UI",Tahoma,sans-serif}
main{max-width:860px;margin:0 auto;padding:24px 18px 80px}
a{color:var(--acc)}h1,h2,h3{line-height:1.4}h1{font-size:1.9rem}
nav{display:flex;gap:14px;flex-wrap:wrap;padding:14px 18px;border-bottom:1px solid #12301f}
pre{background:var(--card);border:1px solid #12301f;border-radius:10px;padding:14px;
overflow:auto;direction:rtl;text-align:right;position:relative}
code{font-family:ui-monospace,Consolas,monospace}
p code,li code,td code{background:var(--card);padding:1px 6px;border-radius:5px}
.try{display:inline-block;margin:0 0 6px;padding:3px 14px;border-radius:8px;
background:var(--acc);color:#04130c;text-decoration:none;font-weight:700;font-size:.9rem}
table{border-collapse:collapse;width:100%}td,th{border:1px solid #12301f;padding:6px 10px}
"""

def try_link(code):
    raw = base64.urlsafe_b64encode(code.encode("utf-8")).decode().rstrip("=")
    if len(raw) > 20000:
        return None
    return PLAYGROUND + "#code=" + raw + "&run=1"

def runnable(code):
    first = code.strip().split("\n")[0] if code.strip() else ""
    return bool(first) and not SHELL.match(first) and not NEEDS_DEVICE.search(code)

def add_buttons(page):
    count = [0]
    def fix(m):
        code = html.unescape(re.sub(r"<[^>]+>", "", m.group(1)))
        if not runnable(code):
            return m.group(0)
        link = try_link(code.rstrip("\n"))
        if not link:
            return m.group(0)
        count[0] += 1
        return ('<a class="try" target="_blank" rel="noopener" href="%s">جرّب ▶</a>' % link) + m.group(0)
    page = re.sub(r"<pre><code[^>]*>(.*?)</code></pre>", fix, page, flags=re.S)
    return page, count[0]

def render(src, title, pages):
    body = markdown.markdown(src, extensions=["fenced_code", "tables"])
    body = re.sub(r'href="(?:docs/)?([^"/#:]+)\.md(#[^"]*)?"', r'href="\1.html\2"', body)
    body, n = add_buttons(body)
    nav = "".join('<a href="%s.html">%s</a>' % (p, p) for p in pages)
    doc = ('<!doctype html><html lang="ar" dir="rtl"><meta charset="utf-8">'
           '<meta name="viewport" content="width=device-width,initial-scale=1">'
           "<title>%s - توثيق APL</title><style>%s</style>"
           '<nav><a href="index.html">الرئيسية</a>%s</nav><main>%s</main></html>')
    return doc % (html.escape(title), CSS, nav, body), n

def main():
    os.makedirs(OUT, exist_ok=True)
    names = sorted(f[:-3] for f in os.listdir(os.path.join(ROOT, "docs")) if f.endswith(".md"))
    total = 0
    jobs = [("index", os.path.join(ROOT, "README.md"))] + [(n, os.path.join(ROOT, "docs", n + ".md")) for n in names]
    for name, path in jobs:
        src = open(path, encoding="utf-8").read()
        title = (re.match(r"#\s*(.+)", src) or [None, name])[1]
        page, n = render(src, title, names)
        open(os.path.join(OUT, name + ".html"), "w", encoding="utf-8").write(page)
        total += n
        print("%s.html: %d try buttons" % (name, n))
    print("total try buttons:", total)

if __name__ == "__main__":
    main()
