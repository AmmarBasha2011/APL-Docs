Last updated: 2026-12-08

# مكتبة logtail_python

مكتبة logtail للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `logtail`.

حزمة Python: [`logtail-python`](https://pypi.org/project/logtail-python/). الرخصة: PSF-2.0. الريبو: [apl-logtail_python](https://github.com/AmmarBasha2011/apl-logtail_python).

## التثبيت

```
عمار مكتبة تحميل logtail_python
```

## الاستخدام

```apl
استورد logtail
```

## الكلمات اللي بتضيفها

**31 عنصراً عربياً** (الدوال: 22، الثوابت: 9).

| الكلمة | بتقابل |
|---|---|
| `لوجتيل_رق_وركير` | `logtail.rq.Worker` |
| `لوجتيل_رق_وركير_بيرفورم_جوب` | `logtail.rq.Worker.perform_job` |
| `لوجتيل_فرام_إنشاء_فرام` | `logtail.frame.create_frame` |
| `لوجتيل_فلوشير_ترانسبورت_فرام` | `logtail.flusher.TransportFrame` |
| `لوجتيل_فلوشير_فلوش_وركير` | `logtail.flusher.FlushWorker` |
| `لوجتيل_فلوشير_فلوش_وركير_ستيب` | `logtail.flusher.FlushWorker.step` |
| `لوجتيل_فلوشير_فلوش_وركير_شغّل` | `logtail.flusher.FlushWorker.run` |
| `لوجتيل_فلوشير_فلوش_وركير_فلوش` | `logtail.flusher.FlushWorker.flush` |
| `لوجتيل_فلوشير_ين_فلوش_وركير` | `logtail.flusher.in_flush_worker` |
| `لوجتيل_فورماتير_لوجتيل_فورماتير` | `logtail.formatter.LogtailFormatter` |
| `لوجتيل_فورماتير_لوجتيل_فورماتير_فورمات` | `logtail.formatter.LogtailFormatter.format` |
| `لوجتيل_هاندلير_لوجتيل_هاندلير` | `logtail.handler.LogtailHandler` |
| `لوجتيل_هاندلير_لوجتيل_هاندلير_فلوش` | `logtail.handler.LogtailHandler.flush` |
| `لوجتيل_هاندلير_لوجتيل_هاندلير_يميت` | `logtail.handler.LogtailHandler.emit` |
| `لوجتيل_هاندلير_لوجتيل_هاندلير_ينسور_فلوش_ثريد_اليف` | `logtail.handler.LogtailHandler.ensure_flush_thread_alive` |
| `لوجتيل_هيلبيرس_لوجتيل_كونتيكست` | `logtail.helpers.LogtailContext` |
| `لوجتيل_هيلبيرس_لوجتيل_كونتيكست_اطوِ` | `logtail.helpers.LogtailContext.collapse` |
| `لوجتيل_هيلبيرس_لوجتيل_كونتيكست_كونتيكست` | `logtail.helpers.LogtailContext.context` |
| `لوجتيل_هيلبيرس_لوجتيل_كونتيكست_يكسيستس` | `logtail.helpers.LogtailContext.exists` |
| `لوجتيل_وبلودير_فاك_500` | `logtail.uploader.Fake500` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-logtail_python/issues) ومعاه الكود ورسالة الخطأ.
