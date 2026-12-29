Last updated: 2026-12-08

# مكتبة xproj

مكتبة xproj للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `xproj`.

حزمة Python: [`xproj`](https://pypi.org/project/xproj/). الرخصة: PSF-2.0. الريبو: [apl-xproj](https://github.com/AmmarBasha2011/apl-xproj).

## التثبيت

```
عمار مكتبة تحميل xproj
```

## الاستخدام

```apl
استورد xproj
```

## الكلمات اللي بتضيفها

**37 عنصراً عربياً** (الدوال: 35، الثوابت: 2).

| الكلمة | بتقابل |
|---|---|
| `كسبروج_اكسيسور_CRS_بروكسي` | `xproj.accessor.CRSProxy` |
| `كسبروج_اكسيسور_بروج_اكسيسور` | `xproj.accessor.ProjAccessor` |
| `كسبروج_اكسيسور_بروج_اكسيسور_اسيجن_كرس` | `xproj.accessor.ProjAccessor.assign_crs` |
| `كسبروج_اكسيسور_بروج_اكسيسور_اسيرت_واحد_كرس_فهرس` | `xproj.accessor.ProjAccessor.assert_one_crs_index` |
| `كسبروج_اكسيسور_بروج_اكسيسور_اكتب_كرس_معلومات` | `xproj.accessor.ProjAccessor.write_crs_info` |
| `كسبروج_اكسيسور_بروج_اكسيسور_امسح_كرس_معلومات` | `xproj.accessor.ProjAccessor.clear_crs_info` |
| `كسبروج_اكسيسور_بروج_اكسيسور_طبّق_كرس` | `xproj.accessor.ProjAccessor.map_crs` |
| `كسبروج_اكسيسور_جيو_اكسيسور_ريجيستري` | `xproj.accessor.GeoAccessorRegistry` |
| `كسبروج_اكسيسور_جيو_اكسيسور_ريجيستري_جلب_اكسيسورس` | `xproj.accessor.GeoAccessorRegistry.get_accessors` |
| `كسبروج_اكسيسور_جيو_اكسيسور_ريجيستري_ريجيستير_اكسيسور` | `xproj.accessor.GeoAccessorRegistry.register_accessor` |
| `كسبروج_اكسيسور_ريجيستير_اكسيسور` | `xproj.accessor.register_accessor` |
| `كسبروج_اكسيسور_هل_كرس_اوار` | `xproj.accessor.is_crs_aware` |
| `كسبروج_اكسيسور_يثير_قاموس_ور_كوارجس` | `xproj.accessor.either_dict_or_kwargs` |
| `كسبروج_تيبينج_CRS_اوار_فهرس` | `xproj.typing.CRSAwareIndex` |
| `كسبروج_تيبينج_CRS_اوار_فهرس_إلى_بانداس_فهرس` | `xproj.typing.CRSAwareIndex.to_pandas_index` |
| `كسبروج_تيبينج_CRS_اوار_فهرس_إنشاء_فاريابليس` | `xproj.typing.CRSAwareIndex.create_variables` |
| `كسبروج_تيبينج_CRS_اوار_فهرس_اربط` | `xproj.typing.CRSAwareIndex.join` |
| `كسبروج_تيبينج_CRS_اوار_فهرس_رينديكس_ليك` | `xproj.typing.CRSAwareIndex.reindex_like` |
| `كسبروج_تيبينج_CRS_اوار_فهرس_سيل` | `xproj.typing.CRSAwareIndex.sel` |
| `كسبروج_تيبينج_CRS_اوار_فهرس_فروم_فاريابليس` | `xproj.typing.CRSAwareIndex.from_variables` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-xproj/issues) ومعاه الكود ورسالة الخطأ.
