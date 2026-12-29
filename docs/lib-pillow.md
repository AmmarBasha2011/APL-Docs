Last updated: 2026-12-05

# مكتبة pillow

فتح وتعديل وحفظ الصور.

التصنيف: صور ورسوم. حزمة Python: [`pillow`](https://pypi.org/project/pillow/). الريبو: [apl-pillow](https://github.com/AmmarBasha2011/apl-pillow).

## التثبيت

```
عمار مكتبة تحميل pillow
```

## مثال كامل

المثال ده اتشغّل فعلاً، والنتيجة تحته هي اللي طلعت (2026-12-05).

```
من PIL استورد Image
صورة = Image.new("RGB", (4, 2), "red")
اطبع(صورة.size, صورة.getpixel((0, 0)))
```

## النتيجة

```
(4, 2) (255, 0, 0)
```

## كلمات من المكتبة

| الكلمة | بتقابل |
|---|---|
| `بايلو_ونيدينتيفيد_يماج_خطأ` | `PIL.UnidentifiedImageError` |
| `بايلو_يماج_جديد` | `PIL.Image.new` |
| `بايلو_يماج_BOX` | `PIL.Image.BOX` |
| `بايلو_يماج_RLE` | `PIL.Image.RLE` |
| `بايلو_يماج_WEB` | `PIL.Image.WEB` |
| `بايلو_يماج_افتح` | `PIL.Image.open` |
| `بايلو_يماج_يفال` | `PIL.Image.eval` |
| `بايلو_يماج_يكسيف` | `PIL.Image.Exif` |
| `بايلو_يماج_ينيت` | `PIL.Image.init` |
| `بايلو_يماج_MESH` | `PIL.Image.MESH` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-pillow/issues) ومعاه الكود ورسالة الخطأ.
