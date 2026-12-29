Last updated: 2026-12-08

# مكتبة honeycomb_beeline

مكتبة beeline للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `beeline`.

حزمة Python: [`honeycomb-beeline`](https://pypi.org/project/honeycomb-beeline/). الرخصة: PSF-2.0. الريبو: [apl-honeycomb_beeline](https://github.com/AmmarBasha2011/apl-honeycomb_beeline).

## التثبيت

```
عمار مكتبة تحميل honeycomb_beeline
```

## الاستخدام

```apl
استورد beeline
```

## الكلمات اللي بتضيفها

**207 عنصراً عربياً** (الدوال: 200، الثوابت: 7).

| الكلمة | بتقابل |
|---|---|
| `بيلين_أضف` | `beeline.add` |
| `بيلين_أضف_تراك_فيلد` | `beeline.add_trace_field` |
| `بيلين_أضف_رولوب_فيلد` | `beeline.add_rollup_field` |
| `بيلين_أضف_فيلد` | `beeline.add_field` |
| `بيلين_أضف_كونتيكست` | `beeline.add_context` |
| `بيلين_أضف_كونتيكست_فيلد` | `beeline.add_context_field` |
| `بيلين_أغلق` | `beeline.close` |
| `بيلين_احذف_تراك_فيلد` | `beeline.remove_trace_field` |
| `بيلين_احذف_كونتيكست_فيلد` | `beeline.remove_context_field` |
| `بيلين_باتش_تورنادو_سجل_استثناء` | `beeline.patch.tornado.log_exception` |
| `بيلين_باتش_تورنادو_سجل_ريكويست` | `beeline.patch.tornado.log_request` |
| `بيلين_باتش_ريكويستس_ريكويست` | `beeline.patch.requests.request` |
| `بيلين_بدء_تراك` | `beeline.start_trace` |
| `بيلين_بدء_سبان` | `beeline.start_span` |
| `بيلين_بروباجات_اند_بدء_تراك` | `beeline.propagate_and_start_trace` |
| `بيلين_بروباجاتيون_افتراضي_هتب_تراك_بارسير_هوك` | `beeline.propagation.default.http_trace_parser_hook` |
| `بيلين_بروباجاتيون_افتراضي_هتب_تراك_بروباجاتيون_هوك` | `beeline.propagation.default.http_trace_propagation_hook` |
| `بيلين_بروباجاتيون_بروباجات_داتاسيت` | `beeline.propagation.propagate_dataset` |
| `بيلين_بروباجاتيون_بروباجاتيون_كونتيكست` | `beeline.propagation.PropagationContext` |
| `بيلين_بروباجاتيون_تيست_بروباجاتيون_تيست_قاموس_ريكويست` | `beeline.propagation.test_propagation.TestDictRequest` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-honeycomb_beeline/issues) ومعاه الكود ورسالة الخطأ.
