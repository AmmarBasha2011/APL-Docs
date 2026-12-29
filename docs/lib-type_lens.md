Last updated: 2026-12-08

# مكتبة type_lens

مكتبة type_lens للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `type_lens`.

حزمة Python: [`type-lens`](https://pypi.org/project/type-lens/). الرخصة: PSF-2.0. الريبو: [apl-type_lens](https://github.com/AmmarBasha2011/apl-type_lens).

## التثبيت

```
عمار مكتبة تحميل type_lens
```

## الاستخدام

```apl
استورد type_lens
```

## الكلمات اللي بتضيفها

**18 عنصراً عربياً** (الدوال: 16، الثوابت: 2).

| الكلمة | بتقابل |
|---|---|
| `نوع_لينس_باراميتير_عرض_باراميتير_عرض` | `type_lens.parameter_view.ParameterView` |
| `نوع_لينس_باراميتير_عرض_باراميتير_عرض_فروم_باراميتير` | `type_lens.parameter_view.ParameterView.from_parameter` |
| `نوع_لينس_تيبينج_جلب_نوع_هينتس` | `type_lens.typing.get_type_hints` |
| `نوع_لينس_تيبينج_فيكس_انوتاتيد_وبتيونال_نوع_هينتس` | `type_lens.typing.fix_annotated_optional_type_hints` |
| `نوع_لينس_كالابل_عرض_كالابل_عرض` | `type_lens.callable_view.CallableView` |
| `نوع_لينس_كالابل_عرض_كالابل_عرض_فروم_كالابل` | `type_lens.callable_view.CallableView.from_callable` |
| `نوع_لينس_نوع_عرض_نوع_عرض` | `type_lens.type_view.TypeView` |
| `نوع_لينس_نوع_عرض_نوع_عرض_ستريب_نوع_الياس` | `type_lens.type_view.TypeView.strip_type_alias` |
| `نوع_لينس_نوع_عرض_نوع_عرض_ستريب_وبتيونال` | `type_lens.type_view.TypeView.strip_optional` |
| `نوع_لينس_نوع_عرض_نوع_عرض_هل_سوبتيب_من` | `type_lens.type_view.TypeView.is_subtype_of` |
| `نوع_لينس_نوع_عرض_نوع_عرض_هل_سوبكلاس_من` | `type_lens.type_view.TypeView.is_subclass_of` |
| `نوع_لينس_نوع_عرض_نوع_عرض_يملك_ينير_سوبتيب_من` | `type_lens.type_view.TypeView.has_inner_subtype_of` |
| `نوع_لينس_وتيلس_ونوراب_انوتاتيون` | `type_lens.utils.unwrap_annotation` |
| `نوع_لينس_يكسك_باراميتير_عرض_خطأ` | `type_lens.exc.ParameterViewError` |
| `نوع_لينس_يكسك_نوع_عرض_خطأ` | `type_lens.exc.TypeViewError` |
| `نوع_لينس_يكسك_نوع_لينس_خطأ` | `type_lens.exc.TypeLensError` |
| `نوع_لينس_باراميتير_عرض_TYPE_تشيكينج` | `type_lens.parameter_view.TYPE_CHECKING` |
| `نوع_لينس_كالابل_عرض_TYPE_تشيكينج` | `type_lens.callable_view.TYPE_CHECKING` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-type_lens/issues) ومعاه الكود ورسالة الخطأ.
