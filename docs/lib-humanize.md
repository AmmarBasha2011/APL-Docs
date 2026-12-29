Last updated: 2026-12-05

# مكتبة humanize

أرقام وأحجام بشكل مقروء للبشر.

التصنيف: نصوص. حزمة Python: [`humanize`](https://pypi.org/project/humanize/). الريبو: [apl-humanize](https://github.com/AmmarBasha2011/apl-humanize).

## التثبيت

```
عمار مكتبة تحميل humanize
```

## مثال كامل

المثال ده اتشغّل فعلاً، والنتيجة تحته هي اللي طلعت (2026-12-05).

```
استورد humanize
اطبع(humanize.intcomma(1234567))
اطبع(humanize.naturalsize(5_000_000))
اطبع(humanize.ordinal(3))
```

## النتيجة

```
1,234,567
5.0 MB
3rd
```

## كلمات من المكتبة

| الكلمة | بتقابل |
|---|---|
| `هيومنايز_وقت_ونيت` | `humanize.time.Unit` |
| `هيومنايز_رقم_قيّد` | `humanize.number.clamp` |
| `هيومنايز_تعريب_فعّل` | `humanize.i18n.activate` |
| `هيومنايز_رقم_متري` | `humanize.number.metric` |
| `هيومنايز_رقم_ترتيبي` | `humanize.number.ordinal` |
| `هيومنايز_رقم_رقم_كلمات` | `humanize.number.intword` |
| `هيومنايز_تعريب_عطّل` | `humanize.i18n.deactivate` |
| `هيومنايز_رقم_رقم_صحفي` | `humanize.number.apnumber` |
| `هيومنايز_رقم_فواصل_أرقام` | `humanize.number.intcomma` |
| `هيومنايز_وقت_يوم_طبيعي` | `humanize.time.naturalday` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-humanize/issues) ومعاه الكود ورسالة الخطأ.
