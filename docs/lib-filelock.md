Last updated: 2026-12-05

# مكتبة filelock

قفل ملف عشان برنامجين ما يكتبوش فيه مع بعض.

التصنيف: نظام. حزمة Python: [`filelock`](https://pypi.org/project/filelock/). الريبو: [apl-filelock](https://github.com/AmmarBasha2011/apl-filelock).

## التثبيت

```
عمار مكتبة تحميل filelock
```

## مثال كامل

المثال ده اتشغّل فعلاً، والنتيجة تحته هي اللي طلعت (2026-12-05).

```
استورد filelock, os, tempfile
مسار = os.path.join(tempfile.gettempdir(), "apl_demo.lock")
قفل = filelock.FileLock(مسار)
مع قفل مثل _:
    اطبع("القفل مقفول؟", قفل.is_locked)
اطبع("بعد الخروج؟", قفل.is_locked)
```

## النتيجة

```
القفل مقفول؟ True
 بعد الخروج؟ False
```

## كلمات من المكتبة

| الكلمة | بتقابل |
|---|---|
| `فايل_لوك_TYPE_تشيكينج` | `filelock.TYPE_CHECKING` |
| `فايل_لوك_اسينسيو_TYPE_تشيكينج` | `filelock.asyncio.TYPE_CHECKING` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-filelock/issues) ومعاه الكود ورسالة الخطأ.
