Last updated: 2026-12-05

# مكتبة jmespath

استعلام داخل JSON بتعبير واحد.

التصنيف: بيانات. حزمة Python: [`jmespath`](https://pypi.org/project/jmespath/). الريبو: [apl-jmespath](https://github.com/AmmarBasha2011/apl-jmespath).

## التثبيت

```
عمار مكتبة تحميل jmespath
```

## مثال كامل

المثال ده اتشغّل فعلاً، والنتيجة تحته هي اللي طلعت (2026-12-05).

```
استورد jmespath
بيانات = {"طلاب": [{"اسم": "أحمد", "درجة": 90}, {"اسم": "سارة", "درجة": 75}]}
اطبع(جيمس_باث_سيرتش('"طلاب"[?"درجة" > `80`]."اسم"', بيانات))
```

## النتيجة

```
['أحمد']
```

## كلمات من المكتبة

| الكلمة | بتقابل |
|---|---|
| `جيمس_باث_سيرتش` | `jmespath.search` |
| `جيمس_باث_كومبيل` | `jmespath.compile` |
| `جيمس_باث_است_بيب` | `jmespath.ast.pipe` |
| `جيمس_باث_است_شريحة` | `jmespath.ast.slice` |
| `جيمس_باث_است_فهرس` | `jmespath.ast.index` |
| `جيمس_باث_است_فيلد` | `jmespath.ast.field` |
| `جيمس_باث_است_يكسبريف` | `jmespath.ast.expref` |
| `جيمس_باث_است_سطّح` | `jmespath.ast.flatten` |
| `جيمس_باث_است_ليتيرال` | `jmespath.ast.literal` |
| `جيمس_باث_ليكسير_ليكسير` | `jmespath.lexer.Lexer` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-jmespath/issues) ومعاه الكود ورسالة الخطأ.
