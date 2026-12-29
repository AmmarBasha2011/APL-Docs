Last updated: 2026-12-05

# مكتبة pytz

المناطق الزمنية والفرق بينها.

التصنيف: وقت. حزمة Python: [`pytz`](https://pypi.org/project/pytz/). الريبو: [apl-pytz](https://github.com/AmmarBasha2011/apl-pytz).

## التثبيت

```
عمار مكتبة تحميل pytz
```

## مثال كامل

المثال ده اتشغّل فعلاً، والنتيجة تحته هي اللي طلعت (2026-12-05).

```
استورد pytz
استورد datetime
توقيت = بيتي_زد_تيميزون("Africa/Cairo")
لحظة = توقيت.localize(datetime.datetime(2026, 7, 1, 12, 0))
اطبع("القاهرة في الصيف:", لحظة.isoformat())
اطبع("الفرق عن UTC:", لحظة.utcoffset())
طوكيو = لحظة.astimezone(بيتي_زد_تيميزون("Asia/Tokyo"))
اطبع("نفس اللحظة في طوكيو:", طوكيو.isoformat())
```

## النتيجة

```
القاهرة في الصيف: 2026-07-01T12:00:00+03:00
 الفرق عن UTC: 3:00:00
 نفس اللحظة في طوكيو: 2026-07-01T18:00:00+09:00
```

## كلمات من المكتبة

| الكلمة | بتقابل |
|---|---|
| `بيتي_زد_اسي` | `pytz.ascii` |
| `بيتي_زد_فيرسيون` | `pytz.VERSION` |
| `بيتي_زد_تيميزون` | `pytz.timezone` |
| `بيتي_زد_ثابت_وفسيت` | `pytz.FixedOffset` |
| `بيتي_زد_افتح_ريساورك` | `pytz.open_resource` |
| `بيتي_زد_OLSEN_فيرسيون` | `pytz.OLSEN_VERSION` |
| `بيتي_زد_OLSON_فيرسيون` | `pytz.OLSON_VERSION` |
| `بيتي_زد_ريساورك_يكسيستس` | `pytz.resource_exists` |
| `بيتي_زد_كسول_كسول_ضبط` | `pytz.lazy.LazySet` |
| `بيتي_زد_كسول_كسول_قائمة` | `pytz.lazy.LazyList` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-pytz/issues) ومعاه الكود ورسالة الخطأ.
