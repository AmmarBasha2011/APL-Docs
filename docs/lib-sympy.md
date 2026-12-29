Last updated: 2026-12-05

# مكتبة sympy

رياضيات رمزية: فك الأقواس والتفاضل وحل المعادلات.

التصنيف: رياضيات. حزمة Python: [`sympy`](https://pypi.org/project/sympy/). الريبو: [apl-sympy](https://github.com/AmmarBasha2011/apl-sympy).

## التثبيت

```
عمار مكتبة تحميل sympy
```

## مثال كامل

المثال ده اتشغّل فعلاً، والنتيجة تحته هي اللي طلعت (2026-12-05).

```
استورد sympy
س = sympy.symbols("س")
اطبع(sympy.expand((س + 1) ** 3))
اطبع(sympy.diff(س ** 3 + 2 * س, س))
اطبع(sympy.solve(س ** 2 - 4, س))
```

## النتيجة

```
س**3 + 3*س**2 + 3*س + 1
 3*س**2 + 2
[-2, 2]
```

## كلمات من المكتبة

| الكلمة | بتقابل |
|---|---|
| `سيمباي_SYMPY_DEBUG` | `sympy.SYMPY_DEBUG` |
| `سيمباي_إحصاءات_رف_كدف` | `sympy.stats.rv.cdf` |
| `سيمباي_كور_أضف_أضف` | `sympy.core.add.Add` |
| `سيمباي_كور_مود_مود` | `sympy.core.mod.Mod` |
| `سيمباي_كور_مول_مول` | `sympy.core.mul.Mul` |
| `سيمباي_كور_يفالف_N` | `sympy.core.evalf.N` |
| `سيمباي_سيتس_سيتس_ضبط` | `sympy.sets.sets.Set` |
| `سيمباي_كور_لوجيك_ور` | `sympy.core.logic.Or` |
| `سيمباي_كور_مول_برود` | `sympy.core.mul.prod` |
| `سيمباي_إحصاءات_رف_جيفين` | `sympy.stats.rv.given` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-sympy/issues) ومعاه الكود ورسالة الخطأ.
