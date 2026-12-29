Last updated: 2026-12-05

# مكتبة colorama

ألوان نص الطرفية على كل الأنظمة.

التصنيف: سطر الأوامر. حزمة Python: [`colorama`](https://pypi.org/project/colorama/). الريبو: [apl-colorama](https://github.com/AmmarBasha2011/apl-colorama).

## التثبيت

```
عمار مكتبة تحميل colorama
```

## مثال كامل

المثال ده اتشغّل فعلاً، والنتيجة تحته هي اللي طلعت (2026-12-05).

```
استورد colorama
تهيئة_الألوان(strip=False)
اطبع(repr(حبر_أحمر + "خطأ" + إعادة_ضبط_اللون))
اطبع(repr(حبر_أخضر + "تمام" + إعادة_ضبط_اللون))
```

## النتيجة

```
'\x1b[31mخطأ\x1b[0m'
 '\x1b[32mتمام\x1b[0m'
```

## كلمات من المكتبة

| الكلمة | بتقابل |
|---|---|
| `تهيئة_الألوان` | `colorama.init` |
| `إيقاف_الألوان` | `colorama.deinit` |
| `إعادة_تهيئة_الألوان` | `colorama.reinit` |
| `إصلاح_طرفية_ويندوز` | `colorama.just_fix_windows_console` |
| `حبر_أحمر` | `colorama.Fore.RED` |
| `خلفية_حمراء` | `colorama.Back.RED` |
| `حبر_أزرق` | `colorama.Fore.BLUE` |
| `حبر_سماوي` | `colorama.Fore.CYAN` |
| `خلفية_زرقاء` | `colorama.Back.BLUE` |
| `خلفية_سماوية` | `colorama.Back.CYAN` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-colorama/issues) ومعاه الكود ورسالة الخطأ.
