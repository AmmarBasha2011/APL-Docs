#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""build_lib_pages.py: صفحات توثيق للمكتبات من ملفات المكتبة نفسها.

كل صفحة بتتبني من:
  apl-library.json     الاسم والحزمة والرخصة
  <name>_funcs.py      جدول الكلمات (دوال وثوابت) — الأعداد بتتحسب من الملف نفسه
  README.md            أي وصف عربي مكتوب بالفعل + سطر الاستيراد

مفيش وصف بيتألّف: اللي مش موجود في الملفات مابيتكتبش.
لو الملفات ناقصة أو مش مقروءة، المكتبة بتتعدّي وبتتحسب في skipped.

    python tools/build_lib_pages.py --names names.txt --docs docs [--limit 200]
"""
import argparse, ast, json, os, sys, urllib.request
from concurrent.futures import ThreadPoolExecutor

RAW = "https://raw.githubusercontent.com/AmmarBasha2011/apl-%s/main/%s"
TABLES = ("FUNCS", "CONSTS", "CONSTANTS", "METHODS", "PROPS")
WORDS_PER_PAGE = 20


def fetch(name, path):
    try:
        req = urllib.request.Request(RAW % (name, path), headers={"User-Agent": "apl-docs"})
        with urllib.request.urlopen(req, timeout=45) as r:
            return r.read().decode("utf-8")
    except Exception:
        return None


def tables(src):
    """كل جدول كلمات في ملف المكتبة: {اسم الجدول: {كلمة: مسار}}."""
    out = {}
    for node in ast.parse(src).body:
        if isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name):
            key = node.targets[0].id
            if any(key.endswith("_" + t) for t in TABLES):
                try:
                    val = ast.literal_eval(node.value)
                except Exception:
                    continue
                if isinstance(val, dict):
                    out[key] = val
    return out


def split_tables(tbl):
    """دوال وثوابت زي ما المكتبة نفسها بتعدّهم في README."""
    funcs, consts = {}, {}
    for key, val in tbl.items():
        (consts if any(key.endswith("_" + t) for t in ("CONSTS", "CONSTANTS")) else funcs).update(val)
    return funcs, consts


def page(name, meta, readme, tbl):
    funcs, consts = split_tables(tbl)
    pkg = meta.get("package") or name
    lic = meta.get("license") or ""
    desc = ""
    if readme:
        for line in readme.splitlines()[1:]:
            line = line.strip()
            if line and not line.startswith(("#", "```", "|", "-", "**")):
                desc = line
                break
    if not desc:
        desc = meta.get("description", "").strip()
    module = ""
    if readme:
        for i, line in enumerate(readme.splitlines()):
            if line.strip().startswith("```") and i + 1 < len(readme.splitlines()):
                nxt = readme.splitlines()[i + 1].strip()
                if nxt.startswith("استورد"):
                    module = nxt
                    break
    lines = ["# مكتبة %s" % name, ""]
    if desc:
        lines += [desc, ""]
    meta_line = "حزمة Python: [`%s`](https://pypi.org/project/%s/)." % (pkg, pkg)
    if lic:
        meta_line += " الرخصة: %s." % lic
    meta_line += " الريبو: [apl-%s](https://github.com/AmmarBasha2011/apl-%s)." % (name, name)
    lines += [meta_line, "", "## التثبيت", "", "```", "عمار مكتبة تحميل %s" % name, "```", ""]
    if module:
        lines += ["## الاستخدام", "", "```apl", module, "```", ""]
    total = len(funcs) + len(consts)
    if total:
        lines += ["## الكلمات اللي بتضيفها", "",
                  "**%d عنصراً عربياً** (الدوال: %d، الثوابت: %d)." % (total, len(funcs), len(consts)), ""]
        rows = list(funcs.items()) + list(consts.items())
        rows = rows[:WORDS_PER_PAGE]
        lines += ["| الكلمة | بتقابل |", "|---|---|"]
        lines += ["| `%s` | `%s` |" % (w, t) for w, t in rows[:WORDS_PER_PAGE]]
        lines += ["", "الجدول الكامل في README ريبو المكتبة.", ""]
    lines += ["## لو لقيت مشكلة", "",
              "افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-%s/issues) "
              "ومعاه الكود ورسالة الخطأ." % name, ""]
    return "\n".join(lines), total


def build(name, docs):
    out = os.path.join(docs, "lib-%s.md" % name)
    if os.path.exists(out):
        return name, "exists", 0
    src = fetch(name, "%s_funcs.py" % name)
    if not src:
        return name, "skip:no-funcs", 0
    try:
        tbl = tables(src)
    except SyntaxError:
        return name, "skip:unreadable", 0
    if not tbl:
        return name, "skip:no-tables", 0
    raw_meta = fetch(name, "apl-library.json")
    try:
        meta = json.loads(raw_meta) if raw_meta else {}
    except ValueError:
        meta = {}
    readme = fetch(name, "README.md") or ""
    text, total = page(name, meta, readme, tbl)
    if not total:
        return name, "skip:no-words", 0
    open(out, "w", encoding="utf-8").write(text)
    return name, "ok", total


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--names", required=True)
    ap.add_argument("--docs", required=True)
    ap.add_argument("--limit", type=int, default=200)
    ap.add_argument("--workers", type=int, default=8)
    a = ap.parse_args()
    names = [l.strip() for l in open(a.names, encoding="utf-8") if l.strip()][: a.limit]
    ok, skipped = [], []
    with ThreadPoolExecutor(max_workers=a.workers) as pool:
        for name, status, total in pool.map(lambda n: build(n, a.docs), names):
            (ok if status == "ok" else skipped).append((name, status, total))
    print("pages:", len(ok), "skipped:", len(skipped), "of", len(names))
    print("skipped detail:", ", ".join("%s(%s)" % (n, s) for n, s, _ in skipped[:12]))
    print("word counts sample:", ", ".join("%s=%d" % (n, t) for n, _, t in ok[:8]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
