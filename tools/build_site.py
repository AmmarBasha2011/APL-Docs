#!/usr/bin/env python3
"""Build the docs site: README.md and docs/*.md -> site/*.html.

The site also gets a search box: tools/build_site.py writes site/search-index.json
(one entry per section: page, heading, text) and every page carries a small script
that searches it in the browser, with Arabic letters normalized so أ/ا and ة/ه match.
Every APL code block gets a "جرّب" button that opens it in the web playground
(the code travels in the link's #fragment, so nothing is sent to a server).
Shell commands, JSON and snippets that need files, input or a local project
file get no button, because the browser can't run them.
Needs the `markdown` package: pip install markdown
"""
import base64, html, json, os, re, sys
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
table{border-collapse:collapse;width:100%;table-layout:fixed}td,th{border:1px solid #12301f;padding:6px 10px;word-break:break-word;overflow-wrap:anywhere}
.search{position:relative;margin:0 0 0 auto}
.search input{background:var(--card);border:1px solid #12301f;color:var(--ink);
border-radius:8px;padding:6px 12px;font:inherit;min-width:220px}
.search .results{position:absolute;top:110%;left:0;right:0;background:var(--card);
border:1px solid #12301f;border-radius:10px;max-height:60vh;overflow:auto;z-index:9;display:none}
.search .results a{display:block;padding:8px 12px;border-bottom:1px solid #12301f;text-decoration:none}
.search .results a b{display:block;font-size:.85rem;color:var(--dim)}
.search .results a:hover{background:#0f261a}
"""

CATALOG_URL = "https://raw.githubusercontent.com/AmmarBasha2011/APL/main/data/libraries.json"
EXAMPLES_URL = "https://raw.githubusercontent.com/AmmarBasha2011/APL-Examples/main/index.json"
CATALOG_PATHS = [os.path.join(ROOT, "apl", "data", "libraries.json"),
                 os.path.join(ROOT, os.pardir, "APL", "data", "libraries.json")]
EXAMPLES_PATHS = [os.path.join(ROOT, "apl-examples", "index.json"),
                  os.path.join(ROOT, os.pardir, "APL-Examples", "index.json")]


def _read_json(path):
    try:
        with open(path, encoding="utf-8") as handle:
            return json.load(handle)
    except (OSError, ValueError):
        return None


def _fetch_json(url):
    import urllib.request
    try:
        with urllib.request.urlopen(url, timeout=20) as response:
            return json.loads(response.read().decode("utf-8"))
    except Exception:  # noqa: BLE001 - الشعار بيتشال لو الرقم مش معروف
        return None


def counts():
    """أرقام الصفحات اللي بتتغير كل يوم، من مصادرها مش مكتوبة بالإيد.

    المكتبات من كتالوج APL (data/libraries.json)، والأمثلة من index.json بتاع
    APL-Examples. البناء بيجيبهم من الشيك أوت أو من الشبكة، ولو الاتنين فشلوا
    الشعار بيتشال من الصفحة بدل ما يتكتب رقم قديم.
    """
    catalog = next((d for d in (_read_json(p) for p in CATALOG_PATHS) if d), None) or _fetch_json(CATALOG_URL)
    examples = next((d for d in (_read_json(p) for p in EXAMPLES_PATHS) if d), None) or _fetch_json(EXAMPLES_URL)
    found = {"{{عدد-المكتبات}}": len(catalog) if isinstance(catalog, list) else None,
             "{{عدد-الأمثلة}}": len(examples) if isinstance(examples, list) else None}
    for token, value in found.items():
        if value is None:
            print("تنبيه: %s مش معروف، بيتشال من الصفحة" % token, file=sys.stderr)
    return found


def fill_counts(text, found):
    for token, value in found.items():
        # الشعار لوحده في نص أو في عنوان: لو الرقم مش معروف بيتشال ومعاه أقواسه
        if value is None:
            text = text.replace("(%s)" % token, "")
            text = text.replace(token, "")
        else:
            text = text.replace(token, str(value))
    return text


def try_link(code):
    raw = base64.urlsafe_b64encode(code.encode("utf-8")).decode().rstrip("=")
    if len(raw) > 20000:
        return None
    return PLAYGROUND + "#code=" + raw + "&run=1"

def runnable(code):
    first = code.strip().split("\n")[0] if code.strip() else ""
    return bool(first) and not SHELL.match(first) and not NEEDS_DEVICE.search(code)

def add_buttons(page, enabled=True):
    if not enabled:
        return page, 0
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

SEARCH_JS = """
(function(){
  var box=document.getElementById('q'), out=document.getElementById('results'), data=null;
  function norm(t){return (t||'').toLowerCase()
    .replace(/[\u064B-\u065F\u0670]/g,'')
    .replace(/[\u0623\u0625\u0622]/g,'\u0627')
    .replace(/\u0649/g,'\u064A').replace(/\u0629/g,'\u0647');}
  function load(){ if(data) return Promise.resolve(data);
    return fetch('search-index.json').then(function(r){return r.json();})
      .then(function(j){data=j;return j;}).catch(function(){data=[];return data;}); }
  function show(items, query){
    if(!items.length){out.innerHTML='<a>مفيش نتائج</a>';out.style.display='block';return;}
    out.innerHTML=items.map(function(it){
      return '<a href="'+it.page+'.html#'+it.anchor+'"><b>'+it.page+' · '+it.heading+'</b>'+it.snippet+'</a>';
    }).join('');
    out.style.display='block';
  }
  function search(){
    var q=norm(box.value.trim());
    if(q.length<2){out.style.display='none';return;}
    load().then(function(index){
      var words=q.split(/\s+/), hits=[];
      index.forEach(function(item){
        var hay=item.hay, score=0;
        for(var i=0;i<words.length;i++){
          var at=hay.indexOf(words[i]);
          if(at<0){score=-1;break;}
          score+= (item.heading&&norm(item.heading).indexOf(words[i])>=0)?5:1;
        }
        if(score>0){hits.push({item:item,score:score});}
      });
      hits.sort(function(a,b){return b.score-a.score;});
      show(hits.slice(0,8).map(function(h){return h.item;}), q);
    });
  }
  box.addEventListener('input', search);
  box.addEventListener('focus', search);
  document.addEventListener('click', function(e){
    if(!e.target.closest('.search')) out.style.display='none';});
})();
"""


def sections(page, html_body, title):
    """One index entry per heading section, so a hit links to the exact spot."""
    parts = re.split(r'(<h[23] id="([^"]+)">)', html_body)
    entries = []
    head = re.sub(r"<[^>]+>", "", parts[0])
    entries.append({"page": page, "anchor": "top", "heading": title,
                    "text": re.sub(r"\s+", " ", head).strip()[:400]})
    for i in range(1, len(parts) - 1, 3):
        anchor = parts[i + 1]
        rest = parts[i + 2] if i + 2 < len(parts) else ""
        heading = re.sub(r"<[^>]+>", "", rest.split("</h")[0]).strip()
        body = re.sub(r"<[^>]+>", " ", rest.split("</h", 1)[-1])
        entries.append({"page": page, "anchor": anchor, "heading": heading or title,
                        "text": re.sub(r"\s+", " ", body).strip()[:400]})
    for entry in entries:
        entry["snippet"] = html.escape(entry["text"][:120])
        entry["hay"] = norm_arabic(entry["heading"] + " " + entry["text"])
        del entry["text"]
    return entries


def norm_arabic(text):
    text = text.lower()
    for marks in ("\u064B\u064C\u064D\u064E\u064F\u0650\u0651\u0652\u0670",):
        for mark in marks:
            text = text.replace(mark, "")
    for source, target in (("أ", "ا"), ("إ", "ا"), ("آ", "ا"), ("ى", "ي"), ("ة", "ه")):
        text = text.replace(source, target)
    return text


def render(src, title, pages, search=True, buttons=True):
    body = markdown.markdown(src, extensions=["fenced_code", "tables", "toc"])
    body = re.sub(r'href="(?:docs/)?([^"/#:]+)\.md(#[^"]*)?"', r'href="\1.html\2"', body)
    body, n = add_buttons(body, buttons)
    nav = "".join('<a href="%s.html">%s</a>' % (p, p) for p in pages) + '<a href="libraries.html">بحث المكتبات</a>' + '<a href="search/">بحث الكلمات</a>' + '<a href="lib/">صفحات المكتبات</a>' + '<a href="health/">صحة الكتالوج</a>' + '<a href="word/">كلمات اللغة</a>'
    search_box = ('<span class="search"><input id="q" type="search" placeholder="دوّر في التوثيق…" '
                  'aria-label="بحث في التوثيق"><span class="results" id="results"></span></span>'
                  '<script>%s</script>' % SEARCH_JS) if search else ""
    doc = ('<!doctype html><html lang="ar" dir="rtl"><meta charset="utf-8">'
           '<meta name="viewport" content="width=device-width,initial-scale=1">'
           "<title>%s - توثيق APL</title><style>%s</style>"
           '<nav><a href="index.html">الرئيسية</a>%s%s</nav><main>%s</main></html>')
    return doc % (html.escape(title), CSS, nav, search_box, body), n

def main():
    import json
    os.makedirs(OUT, exist_ok=True)
    all_names = sorted(f[:-3] for f in os.listdir(os.path.join(ROOT, "docs")) if f.endswith(".md"))
    # صفحات المكتبات الفردية (lib-*) مش في القايمة العلوية: ليها فهرس وصفحة بحث.
    names = [n for n in all_names if not n.startswith("lib-")]
    total = 0
    index = []
    jobs = [("index", os.path.join(ROOT, "README.md"))] + [(n, os.path.join(ROOT, "docs", n + ".md")) for n in all_names]
    found = counts()
    for name, path in jobs:
        src = fill_counts(open(path, encoding="utf-8").read(), found)
        title = (re.match(r"#\s*(.+)", src) or [None, name])[1]
        page, n = render(src, title, names, buttons=not name.startswith("lib-"))
        open(os.path.join(OUT, name + ".html"), "w", encoding="utf-8").write(page)
        index.extend(sections(name, markdown.markdown(
            src, extensions=["fenced_code", "tables", "toc"]), title))
        total += n
        print("%s.html: %d try buttons" % (name, n))
    with open(os.path.join(OUT, "search-index.json"), "w", encoding="utf-8") as handle:
        json.dump(index, handle, ensure_ascii=False)
    print("search index:", len(index), "sections")
    print("total try buttons:", total)

if __name__ == "__main__":
    main()
