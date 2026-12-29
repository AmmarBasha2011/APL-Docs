Last updated: 2026-12-08

# مكتبة uptrace

مكتبة uptrace للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `uptrace`.

حزمة Python: [`uptrace`](https://pypi.org/project/uptrace/). الرخصة: PSF-2.0. الريبو: [apl-uptrace](https://github.com/AmmarBasha2011/apl-uptrace).

## التثبيت

```
عمار مكتبة تحميل uptrace
```

## الاستخدام

```apl
استورد uptrace
```

## الكلمات اللي بتضيفها

**19 عنصراً عربياً** (الدوال: 18، الثوابت: 1).

| الكلمة | بتقابل |
|---|---|
| `وبتراك_تراسيس_كونفيجور_تراسيس` | `uptrace.traces.configure_traces` |
| `وبتراك_دسن_DSN` | `uptrace.dsn.DSN` |
| `وبتراك_دسن_بارس_دسن` | `uptrace.dsn.parse_dsn` |
| `وبتراك_ديسترو_وبتراك_ديسترو` | `uptrace.distro.UptraceDistro` |
| `وبتراك_كلينت_كلينت` | `uptrace.client.Client` |
| `وبتراك_كلينت_كلينت_تراك_ورل` | `uptrace.client.Client.trace_url` |
| `وبتراك_كلينت_كلينت_ريبورت_استثناء` | `uptrace.client.Client.report_exception` |
| `وبتراك_لوجس_كونفيجور_لوجس` | `uptrace.logs.configure_logs` |
| `وبتراك_ميتريكس_كونفيجور_ميتريكس` | `uptrace.metrics.configure_metrics` |
| `وبتراك_وبتراك_تراك_ورل` | `uptrace.uptrace.trace_url` |
| `وبتراك_وبتراك_ريبورت_استثناء` | `uptrace.uptrace.report_exception` |
| `وبتراك_وبتراك_شوتدون` | `uptrace.uptrace.shutdown` |
| `وبتراك_وبتراك_فورك_فلوش` | `uptrace.uptrace.force_flush` |
| `وبتراك_وبتراك_كونفيجور_وبينتيليميتري` | `uptrace.uptrace.configure_opentelemetry` |
| `وبتراك_وتيل_احذف_بريفيكس` | `uptrace.util.remove_prefix` |
| `وبتراك_يد_جينيراتور_وبتراك_يد_جينيراتور` | `uptrace.id_generator.UptraceIdGenerator` |
| `وبتراك_يد_جينيراتور_وبتراك_يد_جينيراتور_جينيرات_تراك_يد` | `uptrace.id_generator.UptraceIdGenerator.generate_trace_id` |
| `وبتراك_يد_جينيراتور_وبتراك_يد_جينيراتور_جينيرات_سبان_يد` | `uptrace.id_generator.UptraceIdGenerator.generate_span_id` |
| `وبتراك_كلينت_DUMMY_SPAN_NAME` | `uptrace.client.DUMMY_SPAN_NAME` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-uptrace/issues) ومعاه الكود ورسالة الخطأ.
