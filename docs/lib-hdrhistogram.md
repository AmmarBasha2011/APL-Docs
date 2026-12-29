Last updated: 2026-12-08

# مكتبة hdrhistogram

مكتبة hdrh للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `hdrh`.

حزمة Python: [`hdrhistogram`](https://pypi.org/project/hdrhistogram/). الرخصة: PSF-2.0. الريبو: [apl-hdrhistogram](https://github.com/AmmarBasha2011/apl-hdrhistogram).

## التثبيت

```
عمار مكتبة تحميل hdrhistogram
```

## الاستخدام

```apl
استورد hdrh
```

## الكلمات اللي بتضيفها

**121 عنصراً عربياً** (الدوال: 116، الثوابت: 5).

| الكلمة | بتقابل |
|---|---|
| `هدره_سجل_هيستوجرام_سجل_ريدير` | `hdrh.log.HistogramLogReader` |
| `هدره_سجل_هيستوجرام_سجل_ريدير_أضف_التالي_ينتيرفال_هيستوجرام` | `hdrh.log.HistogramLogReader.add_next_interval_histogram` |
| `هدره_سجل_هيستوجرام_سجل_ريدير_أغلق` | `hdrh.log.HistogramLogReader.close` |
| `هدره_سجل_هيستوجرام_سجل_ريدير_جلب_التالي_ينتيرفال_هيستوجرام` | `hdrh.log.HistogramLogReader.get_next_interval_histogram` |
| `هدره_سجل_هيستوجرام_سجل_ريدير_جلب_بدء_وقت_سيك` | `hdrh.log.HistogramLogReader.get_start_time_sec` |
| `هدره_سجل_هيستوجرام_سجل_وريتير` | `hdrh.log.HistogramLogWriter` |
| `هدره_سجل_هيستوجرام_سجل_وريتير_أغلق` | `hdrh.log.HistogramLogWriter.close` |
| `هدره_سجل_هيستوجرام_سجل_وريتير_اوتبوت_أساس_وقت` | `hdrh.log.HistogramLogWriter.output_base_time` |
| `هدره_سجل_هيستوجرام_سجل_وريتير_اوتبوت_بدء_وقت` | `hdrh.log.HistogramLogWriter.output_start_time` |
| `هدره_سجل_هيستوجرام_سجل_وريتير_اوتبوت_سجل_فورمات_فيرسيون` | `hdrh.log.HistogramLogWriter.output_log_format_version` |
| `هدره_سجل_هيستوجرام_سجل_وريتير_اوتبوت_كومينت` | `hdrh.log.HistogramLogWriter.output_comment` |
| `هدره_سجل_هيستوجرام_سجل_وريتير_اوتبوت_ليجيند` | `hdrh.log.HistogramLogWriter.output_legend` |
| `هدره_سجل_هيستوجرام_سجل_وريتير_اوتبوت_ينتيرفال_هيستوجرام` | `hdrh.log.HistogramLogWriter.output_interval_histogram` |
| `هدره_فرّغ_فرّغ` | `hdrh.dump.dump` |
| `هدره_كوديك_بيلود_هيدير` | `hdrh.codec.PayloadHeader` |
| `هدره_كوديك_جلب_كلمة_حجم_ين_بايتات_فروم_كوكي` | `hdrh.codec.get_word_size_in_bytes_from_cookie` |
| `هدره_كوديك_جلب_كوكي_أساس` | `hdrh.codec.get_cookie_base` |
| `هدره_كوديك_جلب_كومبريسيون_كوكي` | `hdrh.codec.get_compression_cookie` |
| `هدره_كوديك_جلب_ينكودينج_كوكي` | `hdrh.codec.get_encoding_cookie` |
| `هدره_كوديك_فرّغ_بيلود` | `hdrh.codec.dump_payload` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-hdrhistogram/issues) ومعاه الكود ورسالة الخطأ.
