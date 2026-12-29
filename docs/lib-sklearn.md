Last updated: 2026-12-05

# مكتبة sklearn

تعلّم آلة: نماذج تنبؤ جاهزة.

التصنيف: بيانات. حزمة Python: [`scikit-learn`](https://pypi.org/project/scikit-learn/). الريبو: [apl-sklearn](https://github.com/AmmarBasha2011/apl-sklearn).

## التثبيت

```
عمار مكتبة تحميل sklearn
```

## مثال كامل

المثال ده اتشغّل فعلاً، والنتيجة تحته هي اللي طلعت (2026-12-05).

```
من sklearn.linear_model استورد LinearRegression
نموذج = LinearRegression().fit([[1], [2], [3], [4]], [2, 4, 6, 8])
اطبع("التوقع لـ5:", round(float(نموذج.predict([[5]])[0]), 2))
```

## النتيجة

```
التوقع لـ5: 10.0
```

## كلمات من المكتبة

| الكلمة | بتقابل |
|---|---|
| `سايكيت_سيتوب_مودول` | `sklearn.setup_module` |
| `سايكيت_أساس_كلون` | `sklearn.base.clone` |
| `سايكيت_أساس_اوتلير_ميكسين` | `sklearn.base.OutlierMixin` |
| `سايكيت_أساس_دينسيتي_ميكسين` | `sklearn.base.DensityMixin` |
| `سايكيت_أساس_كلوستير_ميكسين` | `sklearn.base.ClusterMixin` |
| `سايكيت_أساس_هل_ريجريسور` | `sklearn.base.is_regressor` |
| `سايكيت_أساس_هل_كلوستيرير` | `sklearn.base.is_clusterer` |
| `سايكيت_بيبيلين_بيبيلين` | `sklearn.pipeline.Pipeline` |
| `سايكيت_أساس_أساس_يستيماتور` | `sklearn.base.BaseEstimator` |
| `سايكيت_أساس_هل_كلاسيفير` | `sklearn.base.is_classifier` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-sklearn/issues) ومعاه الكود ورسالة الخطأ.
