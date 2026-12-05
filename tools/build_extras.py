#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""build_extras.py: صفحات بتتولّد وقت بناء الموقع (مش بتتخزّن في الريبو).

  site/libraries.html + libraries-index.json   صفحة بحث بالعربي في كل مكتبات APL
  docs/أمثلة-جاهزة-حسب-النوع.md               أمثلة APL-Examples متصنّفة (ويب، بيانات، صور...)
  site/status.json + badge-*.json             حالة المكتبات للشارات في README

المصادر (كلها على GitHub، من غير مفاتيح):
  كتالوج المكتبات   AmmarBasha2011/APL/data/libraries.json  (فرع main)
  فهرس الأمثلة      AmmarBasha2011/APL-Examples/index.json
  حالة الاختبار    فرع status في ريبو APL-Docs، ملف status.json (بيكتبه الاختبار الليلي)
لو أي مصدر مش متاح، الصفحة بتتبني بالباقي ومابتفشلش.

    python tools/build_extras.py            # بعد build_site.py
"""
import html
import json
import os
import re
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "site")
RAW = "https://raw.githubusercontent.com/AmmarBasha2011/%s/%s/%s"


def fetch_json(repo, branch, path):
    try:
        req = urllib.request.Request(RAW % (repo, branch, path), headers={"User-Agent": "apl-docs-build"})
        with urllib.request.urlopen(req, timeout=60) as r:
            return json.loads(r.read().decode("utf-8"))
    except Exception as exc:  # المصدر مش متاح: نكمل من غيره
        print("تحذير: مفيش", repo, path, exc)
        return None


CATS = {
    "ويب": "http https url urls html web server api request cookie cookies route router rest socket email smtp dns webhook",
    "بيانات": "csv stats stat statistics average mean median sql sqlite table dataset histogram frequency aggregate pivot report",
    "صور ورسوم": "image images pixel pixels png ppm pbm bmp svg canvas bitmap mandelbrot turtle plot chart color colors",
    "ألعاب": "game tic hangman snake maze dice guess sudoku chess minesweeper wordle nim quiz",
}


def examples_by_type(examples):
    lines = ["# أمثلة جاهزة حسب النوع", "",
             "الأمثلة دي من [APL-Examples](https://github.com/AmmarBasha2011/APL-Examples) "
             "(%d مثال)، متصنّفة بكلمات من اسم المثال. التصنيف بالاسم بس، فمثال ممكن يتأخر عن مكانه. "
             "شغّل أي مثال بـ `عمار مثال جرب <الرقم>`." % len(examples), "",
             "أمثلة المكتبات (ويب، بيانات، صور) بكودها ونتيجتها في [أشهر المكتبات](المكتبات-الأشهر.md).", ""]
    for cat, words in CATS.items():
        ws = set(words.split())
        hits = [e for e in examples if ws & set(re.split(r"[^a-z0-9]+", (e["file"].rsplit(".", 1)[0]).lower()))]
        lines += ["## %s (%d)" % (cat, len(hits)), ""]
        for e in hits[:60]:
            summ = e["summary"].split("—", 1)[-1].strip()
            lines.append("- [%s](https://github.com/AmmarBasha2011/APL-Examples/blob/main/examples/%s): %s"
                         % (e["number"], e["file"], summ))
        if len(hits) > 60:
            lines.append("- ... و%d مثال تانيين: `عمار مثال بحث <كلمة>`" % (len(hits) - 60))
        lines.append("")
    return "\n".join(lines)


def badge(label, message, color):
    return {"schemaVersion": 1, "label": label, "message": str(message), "color": color}


PAGE = """<!doctype html><html lang="ar" dir="rtl"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>مكتبات APL - بحث</title><style>
:root{--bg:#06110c;--card:#0a1a13;--ink:#e6f5ee;--dim:#8fb3a3;--acc:#3ddc97;--bad:#ff8a8a}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.8 system-ui,"Segoe UI",Tahoma,sans-serif}
main{max-width:900px;margin:0 auto;padding:24px 18px 80px}a{color:var(--acc)}
nav{display:flex;gap:14px;padding:14px 18px;border-bottom:1px solid #12301f}
input{width:100%;background:var(--card);border:1px solid #12301f;color:var(--ink);border-radius:10px;padding:12px 14px;font:inherit}
.card{background:var(--card);border:1px solid #12301f;border-radius:12px;padding:12px 16px;margin:10px 0}
.card h3{margin:0;font-size:1.05rem;direction:ltr;text-align:right}.card p{margin:2px 0 6px;color:var(--dim)}
code{font-family:ui-monospace,Consolas,monospace;background:#06110c;padding:2px 8px;border-radius:6px}
button{background:var(--acc);color:#04130c;border:0;border-radius:8px;padding:2px 12px;font:inherit;cursor:pointer}
.bad{color:var(--bad)}.dim{color:var(--dim)}
</style>
<nav><a href="index.html">التوثيق</a><a href="المكتبات-الأشهر.html">أشهر المكتبات بالأمثلة</a></nav>
<main><h1>مكتبات APL</h1>
<p class="dim" id="meta">جاري التحميل...</p>
<input id="q" type="search" placeholder="اكتب اسم مكتبة (مثل requests أو pandas)..." autofocus>
<div id="out"></div><p><button id="more" hidden>اعرض أكتر</button></p></main>
<script>
(function(){
var out=document.getElementById('out'),q=document.getElementById('q'),meta=document.getElementById('meta'),more=document.getElementById('more');
var libs=[],broken={},shown=0,cur=[],PAGE=40;
function norm(t){return (t||'').toLowerCase().replace(/[_\\-\\s]+/g,'');}
function card(l){
  var name=l[0],cmd='عمار ثبت '+name,bad=broken[name];
  return '<div class="card"><h3>'+name+(bad?' <span class="bad">⚠ مكسورة حالياً</span>':'')+'</h3><p>'+l[3]+'</p>'
   +'<code>'+cmd+'</code> <button data-c="'+cmd+'">نسخ</button> '
   +'<a href="https://github.com/AmmarBasha2011/apl-'+name+'" rel="noopener">الريبو</a>'
   +(l[2]?' · <a href="lib-'+name+'.html">صفحة بالمثال</a>':'')+'</div>';
}
function render(reset){
  if(reset){out.innerHTML='';shown=0;}
  var chunk=cur.slice(shown,shown+PAGE);
  out.insertAdjacentHTML('beforeend',chunk.map(card).join(''));
  shown+=chunk.length;more.hidden=shown>=cur.length;
  if(!cur.length){out.innerHTML='<p class="dim">مفيش مكتبة بالاسم ده. ممكن تكون لسه ماتعملتش.</p>';}
}
function search(){var s=norm(q.value);cur=s?libs.filter(function(l){return norm(l[0]).indexOf(s)>=0||norm(l[3]).indexOf(s)>=0;}):libs.slice(0,200);
  cur.sort(function(a,b){return (b[2]-a[2])||(norm(a[0]).indexOf(s)-norm(b[0]).indexOf(s))||a[0].localeCompare(b[0]);});render(true);}
out.addEventListener('click',function(e){var c=e.target.getAttribute&&e.target.getAttribute('data-c');
  if(c&&navigator.clipboard){navigator.clipboard.writeText(c);e.target.textContent='اتنسخ';}});
more.addEventListener('click',function(){render(false);});q.addEventListener('input',search);
Promise.all([fetch('libraries-index.json').then(function(r){return r.json();}),
 fetch('status.json').then(function(r){return r.json();}).catch(function(){return null;})]).then(function(r){
  libs=r[0];var st=r[1];
  if(st&&st.broken){st.broken.forEach(function(n){broken[n]=1;});}
  meta.textContent=libs.length+' مكتبة'+(st&&st.date?' · آخر اختبار ليلي: '+st.date+' · مكسورة: '+(st.broken||[]).length:' · حالة الاختبار لسه مش منشورة');
  search();});
})();
</script></html>
"""


def main():
    os.makedirs(SITE, exist_ok=True)
    catalog = fetch_json("APL", "main", "data/libraries.json") or []
    docs = {f[4:-3] for f in os.listdir(os.path.join(ROOT, "docs")) if f.startswith("lib-") and f.endswith(".md")}
    index = [[c["name"], c["repo"], 1 if c["name"] in docs else 0,
              html.escape(c.get("title") or "")] for c in catalog]
    with open(os.path.join(SITE, "libraries-index.json"), "w", encoding="utf-8") as f:
        json.dump(index, f, ensure_ascii=False, separators=(",", ":"))
    with open(os.path.join(SITE, "libraries.html"), "w", encoding="utf-8") as f:
        f.write(PAGE)
    status = fetch_json("APL-Docs", "status", "status.json") or {}
    with open(os.path.join(SITE, "status.json"), "w", encoding="utf-8") as f:
        json.dump(status, f, ensure_ascii=False)
    broken = status.get("broken") or []
    badges = {
        "badge-libs.json": badge("مكتبات", len(index), "3ddc97"),
        "badge-tested.json": badge("آخر اختبار", status.get("date") or "لسه", "3ddc97" if status else "lightgrey"),
        "badge-broken.json": badge("مكسورة", len(broken) if status else "?",
                                    ("3ddc97" if not broken else "e05d44") if status else "lightgrey"),
    }
    for name, data in badges.items():
        with open(os.path.join(SITE, name), "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False)
    print("libraries:", len(index), "status:", bool(status))
    examples = fetch_json("APL-Examples", "main", "index.json")
    if examples:
        text = examples_by_type(examples)
        with open(os.path.join(ROOT, "docs", "أمثلة-جاهزة-حسب-النوع.md"), "w", encoding="utf-8") as f:
            f.write(text)
        print("examples page from", len(examples))


if __name__ == "__main__":
    main()
