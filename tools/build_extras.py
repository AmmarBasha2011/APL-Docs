#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""build_extras.py: صفحات بتتولّد وقت بناء الموقع (مش بتتخزّن في الريبو).

  site/libraries.html + libraries-index.json   صفحة بحث بالعربي في كل مكتبات APL
                                                (وفيها بلوك منفصل لنطاق آخر اختبار من status.json)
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
.count{display:flex;flex-wrap:wrap;gap:14px 24px;align-items:flex-start;margin:0 0 16px}
.catalog{margin:0;color:var(--dim);flex:0 0 auto}
.catalog b{display:block;font-size:1.6rem;line-height:1.35;color:var(--ink)}
.tested{background:var(--card);border:1px solid #1f5540;border-radius:12px;padding:10px 14px;flex:1 1 420px;max-width:600px}
.tested h2{margin:0;font-size:.95rem;color:var(--acc);font-weight:700}
.tested .lead{margin:2px 0 8px;font-size:.88rem;color:var(--ink)}
.tested .note{margin:10px 0 0;padding-top:8px;border-top:1px solid #12301f;font-size:.78rem;color:var(--dim)}
.tested dl{display:grid;grid-template-columns:auto 1fr;gap:2px 12px;margin:0;font-size:.9rem}
.tested dt{color:var(--dim)}.tested dd{margin:0}
.tested dd code{padding:1px 6px;direction:ltr;display:inline-block;unicode-bidi:isolate}
</style>
<nav><a href="index.html">التوثيق</a><a href="المكتبات-الأشهر.html">أشهر المكتبات بالأمثلة</a></nav>
<main><h1>مكتبات APL</h1>
<div class="count">
<p class="catalog" id="meta">جاري التحميل...</p>
<section class="tested" id="tested" hidden>
<h2>اللي اتجرّب فعلاً</h2>
<p class="lead" id="tested-lead"></p>
<dl id="tested-rows"></dl>
<p class="note" id="tested-note"></p>
</section>
</div>
<input id="q" type="search" placeholder="اكتب اسم مكتبة (مثل requests أو numpy)..." autofocus>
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
function fmt(v){if(v===undefined||v===null||v==='')return null;return typeof v==='number'?v.toLocaleString('en-US'):String(v);}
function cnt(v){var n=fmt(v);return n===null?null:n+' مكتبة';}
function listed(v,unit){
  if(!v||!v.length)return 'مفيش';
  return v.length+' '+unit+' ('+v.slice(0,6).join('، ')+(v.length>6?' …':'')+')';
}
function noteInto(el,text){
  el.textContent='';
  var parts=String(text).split(/([0-9][0-9A-Za-z:._,+-]*)/);
  for(var i=0;i<parts.length;i++){
    if(!parts[i])continue;
    if(/^[0-9]/.test(parts[i])){
      var b=document.createElement('bdi');b.dir='ltr';b.textContent=parts[i];el.appendChild(b);
    }else{
      el.appendChild(document.createTextNode(parts[i]));
    }
  }
}
function addRow(label,value,asCode){
  if(value===null||value===undefined||value==='')return false;
  var dl=document.getElementById('tested-rows');
  var dt=document.createElement('dt');dt.textContent=label;
  var dd=document.createElement('dd');
  if(asCode){var c=document.createElement('code');c.textContent=value;dd.appendChild(c);}else{dd.textContent=value;}
  dl.appendChild(dt);dl.appendChild(dd);return true;
}
function addCarried(label,v){
  if(v===null)return false;
  var s=String(v),count=null;
  var m=s.match(/\\s*\\(([^)]*)\\)\\s*$/);
  if(m){
    var n=m[1].match(/\\d[\\d,]*/);
    if(n){count=n[0].replace(/,/g,'');}
    s=s.slice(0,m.index).trim();
  }
  var parts=s.split('/').filter(function(p){return p!=='';});
  if(parts.length>2){s=parts.slice(-2).join('/');}
  if(!s)return false;
  var dl=document.getElementById('tested-rows');
  var dt=document.createElement('dt');dt.textContent=label;
  var dd=document.createElement('dd');
  var c=document.createElement('code');c.textContent=s;dd.appendChild(c);
  if(count!==null){dd.appendChild(document.createTextNode(' ('+Number(count).toLocaleString('en-US')+' مكتبة)'));}
  dl.appendChild(dt);dl.appendChild(dd);return true;
}
function testedBlock(st,size){
  if(!st)return;
  var dl=document.getElementById('tested-rows'),note=document.getElementById('tested-note');
  dl.innerHTML='';var any=false;
  var n=fmt(st.tested_catalog);
  if(n!==null){
    var sub='';
    if(typeof st.tested_catalog==='number'&&typeof size==='number'&&st.tested_catalog!==size){
      sub=' من أصل '+size.toLocaleString('en-US')+' في الكتالوج الحالي';
    }
    any=addRow('اللي اتجرّب',n+' مكتبة'+sub)||any;
  }
  any=addRow('الـSHA المختبَر',fmt(st.tested_sha||st.apl_sha),true)||any;
  any=addRow('نوع التغطية',fmt(st.coverage_mode),true)||any;
  if(st.libraries){
    var L=st.libraries;
    any=addRow('مكتبات الكتالوج',cnt(L.catalog))||any;
    any=addRow('موجودة على الجهاز دلوقتي',cnt(L.installed))||any;
    any=addRow('شغّالة وقت الفحص (مش شرط موجودة دلوقتي)',cnt(L.verified))||any;
    if(L.verified_present_now!=null){any=addRow('متحقّقة وموجودة دلوقتي',cnt(L.verified_present_now))||any;}
    any=addRow('محتاجة تصليح',cnt(L.needs_repair))||any;
    any=addRow('مش متسطبة خالص',cnt(L.never_installed))||any;
  }
  any=addCarried('حزم متنقّلة من',fmt(st.carried_from))||any;
  any=addRow('اتسطّبت جديدة',cnt(st.installed_fresh))||any;
  any=addRow('اتعاد استخدامها',cnt(st.reused))||any;
  var imp=st.import_ok;
  if(typeof imp==='boolean'){imp=imp?'أيوه':'لأ';}
  any=addRow('الاستيراد نجح',cnt(imp)||fmt(imp))||any;
  if(typeof st.import_ok==='number'&&typeof st.tested_catalog==='number'&&st.tested_catalog>st.import_ok){
    any=addRow('مش متستوردة',cnt(st.tested_catalog-st.import_ok))||any;
  }
  var ep=fmt(st.examples_pass),et=fmt(st.examples_total);
  if(ep!==null&&et!==null){any=addRow('الأمثلة',ep+' من '+et)||any;}
  else if(ep!==null){any=addRow('أمثلة عدّت',ep)||any;}
  any=addRow('مكسورة',Array.isArray(st.broken)?listed(st.broken,'مكتبة'):null)||any;
  any=addRow('تعارضات',Array.isArray(st.conflicts)?listed(st.conflicts,'تعارض'):null)||any;
  any=addRow('وقت التحقق',fmt(st.verified_at))||any;
  any=addRow('تاريخ اللقطة',fmt(st.date))||any;
  var lead=document.getElementById('tested-lead');
  var t=fmt(st.tested_catalog),sha=fmt(st.tested_sha||st.apl_sha),line;
  if(t!==null){
    line='الاختبار ده شغّل '+t+' مكتبة'+(sha!==null?' عند '+sha:'')+
      ((st.coverage_mode==='delta'||(typeof st.reused==='number'&&st.reused>0))?'، والتسطيبات القديمة ماتجرّبتش تاني':'')+'.';
  }else{
    line='دي لقطة اختبار واحدة، مش عدد المكتبات اللي في الكتالوج الحالي.';
  }
  noteInto(lead,line);
  var receipt=fmt(st.note);
  note.hidden=receipt===null;
  if(receipt!==null){noteInto(note,receipt);}
  document.getElementById('tested').hidden=!any;
}
Promise.all([fetch('libraries-index.json').then(function(r){return r.json();}),
 fetch('status.json').then(function(r){return r.json();}).catch(function(){return null;})]).then(function(r){
  libs=r[0];var st=r[1];
  if(st&&st.broken){st.broken.forEach(function(n){broken[n]=1;});}
  var big=document.createElement('b');big.textContent=libs.length.toLocaleString('en-US');
  meta.textContent='';meta.appendChild(big);
  meta.appendChild(document.createTextNode('مكتبة في الكتالوج الحالي'+(st?'':' · حالة الاختبار لسه مش منشورة')));
  testedBlock(st,libs.length);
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
