Last updated: 2026-12-05

# مكتبة cryptography

تشفير وفك تشفير بطريقة آمنة.

التصنيف: أمان. حزمة Python: [`cryptography`](https://pypi.org/project/cryptography/). الريبو: [apl-cryptography](https://github.com/AmmarBasha2011/apl-cryptography).

## التثبيت

```
عمار مكتبة تحميل cryptography
```

## مثال كامل

المثال ده اتشغّل فعلاً، والنتيجة تحته هي اللي طلعت (2026-12-05).

```
من cryptography.fernet استورد Fernet
مفتاح = Fernet.generate_key()
مشفّر = Fernet(مفتاح).encrypt("سر مهم".encode("utf-8"))
اطبع("النص المشفّر مختلف:", مشفّر != "سر مهم".encode("utf-8"))
اطبع("بعد فك التشفير:", Fernet(مفتاح).decrypt(مشفّر).decode("utf-8"))
```

## النتيجة

```
النص المشفّر مختلف: True
 بعد فك التشفير: سر مهم
```

## كلمات من المكتبة

| الكلمة | بتقابل |
|---|---|
| `كريبتوغرافي_وتيلس_ينوم` | `cryptography.utils.Enum` |
| `كريبتوغرافي_وتيلس_ديبريكاتيد` | `cryptography.utils.deprecated` |
| `كريبتوغرافي_كس_509_اسم_اسم` | `cryptography.x509.name.Name` |
| `كريبتوغرافي_كس_509_أساس_فيرسيون` | `cryptography.x509.base.Version` |
| `كريبتوغرافي_كس_509_أساس_اتريبوت` | `cryptography.x509.base.Attribute` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-cryptography/issues) ومعاه الكود ورسالة الخطأ.
