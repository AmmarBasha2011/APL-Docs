Last updated: 2026-12-05

# مكتبة rich

جداول وألوان وتنسيق جميل في الطرفية.

التصنيف: سطر الأوامر. حزمة Python: [`rich`](https://pypi.org/project/rich/). الريبو: [apl-rich](https://github.com/AmmarBasha2011/apl-rich).

## التثبيت

```
عمار مكتبة تحميل rich
```

## مثال كامل

المثال ده اتشغّل فعلاً، والنتيجة تحته هي اللي طلعت (2026-12-05).

```
استورد rich
من rich.console استورد Console
وحدة = ريتش_كونسول_كونسول(width=40, force_terminal=False, color_system=None)
جدول = ريتش_تابل_تابل("الاسم", "العمر")
جدول.add_row("أحمد", "30")
جدول.add_row("سارة", "25")
وحدة.print(جدول)
```

## النتيجة

```
┏━━━━━━━┳━━━━━━━┓
┃ الاسم ┃ العمر ┃
┡━━━━━━━╇━━━━━━━┩
│ أحمد  │ 30    │
│ سارة  │ 25    │
└───────┴───────┘
```

## كلمات من المكتبة

| الكلمة | بتقابل |
|---|---|
| `ريتش_برينت` | `rich.print` |
| `ريتش_ينسبيكت` | `rich.inspect` |
| `ريتش_برينت_جسون` | `rich.print_json` |
| `ريتش_جلب_كونسول` | `rich.get_console` |
| `ريتش_ريكونفيجور` | `rich.reconfigure` |
| `ريتش_TYPE_تشيكينج` | `rich.TYPE_CHECKING` |
| `ريتش_بار_بار` | `rich.bar.Bar` |
| `ريتش_بوكس_بوكس` | `rich.box.Box` |
| `ريتش_تابل_رو` | `rich.table.Row` |
| `ريتش_تري_تري` | `rich.tree.Tree` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-rich/issues) ومعاه الكود ورسالة الخطأ.
