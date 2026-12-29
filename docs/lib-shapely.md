Last updated: 2026-12-05

# مكتبة shapely

أشكال هندسية ومساحات وعلاقات بينها.

التصنيف: بيانات. حزمة Python: [`shapely`](https://pypi.org/project/shapely/). الريبو: [apl-shapely](https://github.com/AmmarBasha2011/apl-shapely).

## التثبيت

```
عمار مكتبة تحميل shapely
```

## مثال كامل

المثال ده اتشغّل فعلاً، والنتيجة تحته هي اللي طلعت (2026-12-05).

```
من shapely.geometry استورد Point, Polygon
مربع = Polygon([(0, 0), (4, 0), (4, 4), (0, 4)])
اطبع("المساحة:", مربع.area)
اطبع("النقطة جوه؟", مربع.contains(Point(2, 2)))
```

## النتيجة

```
المساحة: 16.0
 النقطة جوه؟ True
```

## كلمات من المكتبة

| الكلمة | بتقابل |
|---|---|
| `شيبلي_وبس_سناب` | `shapely.ops.snap` |
| `شيبلي_وكب_حمّل` | `shapely.wkb.load` |
| `شيبلي_وكب_فرّغ` | `shapely.wkb.dump` |
| `شيبلي_وكت_حمّل` | `shapely.wkt.load` |
| `شيبلي_وكت_فرّغ` | `shapely.wkt.dump` |
| `شيبلي_وكب_دومبس` | `shapely.wkb.dumps` |
| `شيبلي_وكب_لودس` | `shapely.wkb.loads` |
| `شيبلي_وكت_دومبس` | `shapely.wkt.dumps` |
| `شيبلي_وكت_لودس` | `shapely.wkt.loads` |
| `شيبلي_يو_إلى_وكب` | `shapely.io.to_wkb` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-shapely/issues) ومعاه الكود ورسالة الخطأ.
