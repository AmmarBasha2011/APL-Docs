#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""build_libs.py: صفحات توثيق للمكتبات الأشهر، كل صفحة فيها مثال اتشغّل فعلاً.

لكل مكتبة في libs/libs.json فيه ملف libs/<اسم>/مثال.apl. السكريبت بيشغّل المثال
بـAPL الحقيقي، ولو نجح بيكتب docs/lib-<اسم>.md فيه الكود والنتيجة اللي طلعت فعلاً
وجدول بكلمات المكتبة من README بتاعها. لو المثال فشل، الصفحة ماتتكتبش وبيتطبع الخطأ.

    python tools/build_libs.py --apl /path/to/APL/apl.py --python /path/to/python3.11
    python tools/build_libs.py --only numpy tabulate

بيحتاج إن المكتبات متسطّبة (عمار مكتبة تحميل <اسم>) وحزم Python بتاعتها موجودة.
"""
import argparse
import datetime
import json
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BIDI = re.compile("[\u202a-\u202e\u2066-\u2069]")
ROW = re.compile(r"^\| `([^`]*)` \| `([^`]*)` \|")


def words(lib_dir, limit=10):
    path = os.path.join(lib_dir, "README.md")
    if not os.path.exists(path):
        return []
    rows = []
    for line in open(path, encoding="utf-8"):
        m = ROW.match(line)
        if m and len(m.group(1)) < 32 and not m.group(1).startswith("_"):
            rows.append((m.group(1), m.group(2)))
    rows.sort(key=lambda r: (r[1].count("."), len(r[1])))
    return rows[:limit]


def run_example(python, apl, folder):
    env = dict(os.environ)
    env.pop("PYTHONPATH", None)
    env["PYTHONIOENCODING"] = "utf-8"
    env["PYTHONUTF8"] = "1"
    p = subprocess.run([python, apl, "شغل", "مثال.apl"], cwd=folder, env=env,
                       capture_output=True, text=True, timeout=120)
    out = BIDI.sub("", p.stdout).strip("\n")
    out = "\n".join(line.rstrip() for line in out.split("\n"))
    return p.returncode, out.strip(), p.stderr


def page(name, pkg, category, desc, code, out, rows, stamp):
    title = "مكتبة %s" % name
    lines = ["# %s" % title, "", desc, "",
             "التصنيف: %s. حزمة Python: [`%s`](https://pypi.org/project/%s/). "
             "الريبو: [apl-%s](https://github.com/AmmarBasha2011/apl-%s)." % (category, pkg, pkg, name, name),
             "", "## التثبيت", "", "```", "عمار مكتبة تحميل %s" % name, "```", "",
             "## مثال كامل", "", "المثال ده اتشغّل فعلاً، والنتيجة تحته هي اللي طلعت (%s)." % stamp, "",
             "```", code.rstrip("\n"), "```", "", "## النتيجة", "", "```", out, "```", ""]
    if rows:
        lines += ["## كلمات من المكتبة", "", "| الكلمة | بتقابل |", "|---|---|"]
        lines += ["| `%s` | `%s` |" % r for r in rows]
        lines += ["", "الجدول الكامل في README ريبو المكتبة.", ""]
    lines += ["## لو لقيت مشكلة", "",
              "افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-%s/issues) "
              "ومعاه الكود ورسالة الخطأ." % name, ""]
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--apl", required=True)
    ap.add_argument("--python", default=sys.executable)
    ap.add_argument("--libs-home", default=os.path.expanduser("~/.apl/libraries"))
    ap.add_argument("--only", nargs="*")
    a = ap.parse_args()
    spec = json.load(open(os.path.join(ROOT, "libs", "libs.json"), encoding="utf-8"))
    stamp = datetime.date.today().isoformat()
    ok, bad = [], []
    for name, (pkg, category, desc) in spec.items():
        if a.only and name not in a.only:
            continue
        folder = os.path.join(ROOT, "libs", name)
        code = open(os.path.join(folder, "مثال.apl"), encoding="utf-8").read()
        rc, out, err = run_example(a.python, a.apl, folder)
        if rc != 0 or not out:
            bad.append(name)
            print("FAIL", name, err[-300:] or out[-300:])
            continue
        text = page(name, pkg, category, desc, code, out, words(os.path.join(a.libs_home, name)), stamp)
        open(os.path.join(ROOT, "docs", "lib-%s.md" % name), "w", encoding="utf-8").write(text)
        ok.append(name)
        print("ok", name)
    if not a.only:
        write_index(spec, ok)
    print("%d ok, %d failed %s" % (len(ok), len(bad), bad))
    return 1 if bad else 0


def write_index(spec, ok):
    cats = {}
    for name in ok:
        cats.setdefault(spec[name][1], []).append(name)
    lines = ["# أشهر المكتبات بالأمثلة", "",
             "%d مكتبة من الأشهر في بايثون، لكل واحدة صفحة فيها وصف وأمر التثبيت ومثال كامل "
             "اتشغّل فعلاً مع نتيجته الحقيقية. باقي المكتبات (أكتر من 3000) في [صفحة البحث](libraries.html)." % len(ok), ""]
    for cat in sorted(cats):
        lines += ["## %s" % cat, ""]
        for n in sorted(cats[cat]):
            lines.append("- [%s](lib-%s.md): %s" % (n, n, spec[n][2]))
        lines.append("")
    open(os.path.join(ROOT, "docs", "المكتبات-الأشهر.md"), "w", encoding="utf-8").write("\n".join(lines))


if __name__ == "__main__":
    sys.exit(main())
