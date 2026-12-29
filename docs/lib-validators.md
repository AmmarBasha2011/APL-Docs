Last updated: 2026-12-05

# مكتبة validators

التحقق من البريد والروابط وعناوين IP.

التصنيف: نصوص. حزمة Python: [`validators`](https://pypi.org/project/validators/). الريبو: [apl-validators](https://github.com/AmmarBasha2011/apl-validators).

## التثبيت

```
عمار مكتبة تحميل validators
```

## مثال كامل

المثال ده اتشغّل فعلاً، والنتيجة تحته هي اللي طلعت (2026-12-05).

```
استورد validators
اطبع("بريد صحيح؟", bool(بريد_صحيح("ammar@example.com")))
اطبع("بريد غلط؟", bool(بريد_صحيح("ammar@")))
اطبع("رابط صحيح؟", bool(رابط_صحيح("https://github.com")))
اطبع("آيبي صحيح؟", bool(آيبي4_صحيح("192.168.1.10")))
```

## النتيجة

```
بريد صحيح؟ True
 بريد غلط؟ False
 رابط صحيح؟ True
 آيبي صحيح؟ True
```

## كلمات من المكتبة

| الكلمة | بتقابل |
|---|---|
| `رابط_صحيح` | `validators.url` |
| `هاش_ام_دي5_صحيح` | `validators.md5` |
| `بطاقة_جي_سي_بي` | `validators.jcb` |
| `آيبي4_صحيح` | `validators.ipv4` |
| `آيبي6_صحيح` | `validators.ipv6` |
| `آيبان_صحيح` | `validators.iban` |
| `كود_سين_صحيح` | `validators.isin` |
| `كرون_صحيح` | `validators.cron` |
| `سلَغ_صحيح` | `validators.slug` |
| `هاش_شا1_صحيح` | `validators.sha1` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-validators/issues) ومعاه الكود ورسالة الخطأ.
