Last updated: 2026-12-05

# مكتبة openpyxl

قراءة وكتابة ملفات Excel.

التصنيف: ملفات. حزمة Python: [`openpyxl`](https://pypi.org/project/openpyxl/). الريبو: [apl-openpyxl](https://github.com/AmmarBasha2011/apl-openpyxl).

## التثبيت

```
عمار مكتبة تحميل openpyxl
```

## مثال كامل

المثال ده اتشغّل فعلاً، والنتيجة تحته هي اللي طلعت (2026-12-05).

```
استورد openpyxl, io
كتاب = openpyxl.Workbook()
ورقة = كتاب.active
ورقة.append(["الاسم", "الدرجة"])
ورقة.append(["أحمد", 90])
مخزن = io.BytesIO()
كتاب.save(مخزن)
مخزن.seek(0)
قيم = []
لكل سطر_خلايا في openpyxl.load_workbook(مخزن).active.iter_rows(values_only=True):
    قيم.append(list(سطر_خلايا))
اطبع(قيم)
```

## النتيجة

```
[['الاسم', 'الدرجة'], ['أحمد', 90]]
```

## كلمات من المكتبة

| الكلمة | بتقابل |
|---|---|
| `أوبن_بي_إكس_إل_LXML` | `openpyxl.LXML` |
| `أوبن_بي_إكس_إل_DEBUG` | `openpyxl.DEBUG` |
| `أوبن_بي_إكس_إل_NUMPY` | `openpyxl.NUMPY` |
| `أوبن_بي_إكس_إل_ديفوسيدكسمل` | `openpyxl.DEFUSEDXML` |
| `أوبن_بي_إكس_إل_كسمل_LXML` | `openpyxl.xml.LXML` |
| `أوبن_بي_إكس_إل_كسمل_ديفوسيدكسمل` | `openpyxl.xml.DEFUSEDXML` |
| `أوبن_بي_إكس_إل_كومبات_دومي_كود` | `openpyxl.compat.DummyCode` |
| `أوبن_بي_إكس_إل_ديسكريبتورس_صارم` | `openpyxl.descriptors.Strict` |
| `أوبن_بي_إكس_إل_سيل_سيل_سيل` | `openpyxl.cell.cell.Cell` |
| `أوبن_بي_إكس_إل_سيل_نص_نص` | `openpyxl.cell.text.Text` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-openpyxl/issues) ومعاه الكود ورسالة الخطأ.
