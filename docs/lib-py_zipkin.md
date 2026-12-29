Last updated: 2026-12-08

# مكتبة py_zipkin

مكتبة py_zipkin للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `py_zipkin`.

حزمة Python: [`py-zipkin`](https://pypi.org/project/py-zipkin/). الرخصة: PSF-2.0. الريبو: [apl-py_zipkin](https://github.com/AmmarBasha2011/apl-py_zipkin).

## التثبيت

```
عمار مكتبة تحميل py_zipkin
```

## الاستخدام

```apl
استورد py_zipkin
```

## الكلمات اللي بتضيفها

**79 عنصراً عربياً** (الدوال: 75، الثوابت: 4).

| الكلمة | بتقابل |
|---|---|
| `بي_زيبكين_استثناء_زيبكين_خطأ` | `py_zipkin.exception.ZipkinError` |
| `بي_زيبكين_ترانسبورت_أساس_ترانسبورت_هاندلير` | `py_zipkin.transport.BaseTransportHandler` |
| `بي_زيبكين_ترانسبورت_أساس_ترانسبورت_هاندلير_جلب_أقصى_بيلود_بايتات` | `py_zipkin.transport.BaseTransportHandler.get_max_payload_bytes` |
| `بي_زيبكين_ترانسبورت_أساس_ترانسبورت_هاندلير_سيند` | `py_zipkin.transport.BaseTransportHandler.send` |
| `بي_زيبكين_ترانسبورت_سيمبل_HTTP_ترانسبورت` | `py_zipkin.transport.SimpleHTTPTransport` |
| `بي_زيبكين_ترانسبورت_سيمبل_HTTP_ترانسبورت_جلب_أقصى_بيلود_بايتات` | `py_zipkin.transport.SimpleHTTPTransport.get_max_payload_bytes` |
| `بي_زيبكين_ترانسبورت_سيمبل_HTTP_ترانسبورت_سيند` | `py_zipkin.transport.SimpleHTTPTransport.send` |
| `بي_زيبكين_ترانسبورت_ونكنون_ينكودينج` | `py_zipkin.transport.UnknownEncoding` |
| `بي_زيبكين_تسجيل_هيلبير_زيبكين_باتش_سيندير` | `py_zipkin.logging_helper.ZipkinBatchSender` |
| `بي_زيبكين_تسجيل_هيلبير_زيبكين_باتش_سيندير_أضف_سبان` | `py_zipkin.logging_helper.ZipkinBatchSender.add_span` |
| `بي_زيبكين_تسجيل_هيلبير_زيبكين_باتش_سيندير_فلوش` | `py_zipkin.logging_helper.ZipkinBatchSender.flush` |
| `بي_زيبكين_تسجيل_هيلبير_زيبكين_تسجيل_كونتيكست` | `py_zipkin.logging_helper.ZipkinLoggingContext` |
| `بي_زيبكين_تسجيل_هيلبير_زيبكين_تسجيل_كونتيكست_إيقاف` | `py_zipkin.logging_helper.ZipkinLoggingContext.stop` |
| `بي_زيبكين_تسجيل_هيلبير_زيبكين_تسجيل_كونتيكست_بدء` | `py_zipkin.logging_helper.ZipkinLoggingContext.start` |
| `بي_زيبكين_تسجيل_هيلبير_زيبكين_تسجيل_كونتيكست_يميت_سبانس` | `py_zipkin.logging_helper.ZipkinLoggingContext.emit_spans` |
| `بي_زيبكين_ثريد_لوكال_اسحب_زيبكين_اترس` | `py_zipkin.thread_local.pop_zipkin_attrs` |
| `بي_زيبكين_ثريد_لوكال_بوش_زيبكين_اترس` | `py_zipkin.thread_local.push_zipkin_attrs` |
| `بي_زيبكين_ثريد_لوكال_جلب_ثريد_لوكال_زيبكين_اترس` | `py_zipkin.thread_local.get_thread_local_zipkin_attrs` |
| `بي_زيبكين_ثريد_لوكال_جلب_ثريد_لوكال_سبان_ستوراج` | `py_zipkin.thread_local.get_thread_local_span_storage` |
| `بي_زيبكين_ثريد_لوكال_جلب_زيبكين_اترس` | `py_zipkin.thread_local.get_zipkin_attrs` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-py_zipkin/issues) ومعاه الكود ورسالة الخطأ.
