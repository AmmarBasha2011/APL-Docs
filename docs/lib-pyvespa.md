Last updated: 2026-12-08

# مكتبة pyvespa

مكتبة vespa للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `vespa`.

حزمة Python: [`pyvespa`](https://pypi.org/project/pyvespa/). الرخصة: PSF-2.0. الريبو: [apl-pyvespa](https://github.com/AmmarBasha2011/apl-pyvespa).

## التثبيت

```
عمار مكتبة تحميل pyvespa
```

## الاستخدام

```apl
استورد vespa
```

## الكلمات اللي بتضيفها

**386 عنصراً عربياً** (الدوال: 375، الثوابت: 11).

| الكلمة | بتقابل |
|---|---|
| `فيسبا_ابليكاتيون_جلب_بروفيلينج_بارامس` | `vespa.application.get_profiling_params` |
| `فيسبا_ابليكاتيون_ريس_فور_ستاتوس` | `vespa.application.raise_for_status` |
| `فيسبا_ابليكاتيون_فيسبا` | `vespa.application.Vespa` |
| `فيسبا_ابليكاتيون_فيسبا_احذف_بيانات` | `vespa.application.Vespa.delete_data` |
| `فيسبا_ابليكاتيون_فيسبا_احذف_كل_دوكس` | `vespa.application.Vespa.delete_all_docs` |
| `فيسبا_ابليكاتيون_فيسبا_اسينسيو` | `vespa.application.Vespa.asyncio` |
| `فيسبا_ابليكاتيون_فيسبا_اسينك` | `vespa.application.VespaAsync` |
| `فيسبا_ابليكاتيون_فيسبا_اسينك_احذف_بيانات` | `vespa.application.VespaAsync.delete_data` |
| `فيسبا_ابليكاتيون_فيسبا_اسينك_جلب_بيانات` | `vespa.application.VespaAsync.get_data` |
| `فيسبا_ابليكاتيون_فيسبا_اسينك_حدّث_بيانات` | `vespa.application.VespaAsync.update_data` |
| `فيسبا_ابليكاتيون_فيسبا_اسينك_فيد_بيانات_بوينت` | `vespa.application.VespaAsync.feed_data_point` |
| `فيسبا_ابليكاتيون_فيسبا_اسينك_كويري` | `vespa.application.VespaAsync.query` |
| `فيسبا_ابليكاتيون_فيسبا_انتظار_فور_ابليكاتيون_وب` | `vespa.application.Vespa.wait_for_application_up` |
| `فيسبا_ابليكاتيون_فيسبا_بريديكت` | `vespa.application.Vespa.predict` |
| `فيسبا_ابليكاتيون_فيسبا_تزامن` | `vespa.application.VespaSync` |
| `فيسبا_ابليكاتيون_فيسبا_تزامن_احذف_بيانات` | `vespa.application.VespaSync.delete_data` |
| `فيسبا_ابليكاتيون_فيسبا_تزامن_احذف_كل_دوكس` | `vespa.application.VespaSync.delete_all_docs` |
| `فيسبا_ابليكاتيون_فيسبا_تزامن_بريديكت` | `vespa.application.VespaSync.predict` |
| `فيسبا_ابليكاتيون_فيسبا_تزامن_جلب_بيانات` | `vespa.application.VespaSync.get_data` |
| `فيسبا_ابليكاتيون_فيسبا_تزامن_جلب_موديل_يندبوينت` | `vespa.application.VespaSync.get_model_endpoint` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-pyvespa/issues) ومعاه الكود ورسالة الخطأ.
