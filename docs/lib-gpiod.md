Last updated: 2026-12-08

# مكتبة gpiod

مكتبة gpiod للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `gpiod`.

حزمة Python: [`gpiod`](https://pypi.org/project/gpiod/). الرخصة: PSF-2.0. الريبو: [apl-gpiod](https://github.com/AmmarBasha2011/apl-gpiod).

## التثبيت

```
عمار مكتبة تحميل gpiod
```

## الاستخدام

```apl
استورد gpiod
```

## الكلمات اللي بتضيفها

**39 عنصراً عربياً** (الدوال: 36، الثوابت: 3).

| الكلمة | بتقابل |
|---|---|
| `جبيود_استثناء_تشيب_كلوسيد_خطأ` | `gpiod.exception.ChipClosedError` |
| `جبيود_استثناء_ريكويست_ريليسيد_خطأ` | `gpiod.exception.RequestReleasedError` |
| `جبيود_تشيب_تشيب` | `gpiod.chip.Chip` |
| `جبيود_تشيب_تشيب_أغلق` | `gpiod.chip.Chip.close` |
| `جبيود_تشيب_تشيب_اقرأ_معلومات_يفينت` | `gpiod.chip.Chip.read_info_event` |
| `جبيود_تشيب_تشيب_انتظار_معلومات_يفينت` | `gpiod.chip.Chip.wait_info_event` |
| `جبيود_تشيب_تشيب_جلب_سطر_معلومات` | `gpiod.chip.Chip.get_line_info` |
| `جبيود_تشيب_تشيب_جلب_معلومات` | `gpiod.chip.Chip.get_info` |
| `جبيود_تشيب_تشيب_ريكويست_أسطر` | `gpiod.chip.Chip.request_lines` |
| `جبيود_تشيب_تشيب_سطر_وفسيت_فروم_يد` | `gpiod.chip.Chip.line_offset_from_id` |
| `جبيود_تشيب_تشيب_فيلينو` | `gpiod.chip.Chip.fileno` |
| `جبيود_تشيب_تشيب_واتش_سطر_معلومات` | `gpiod.chip.Chip.watch_line_info` |
| `جبيود_تشيب_تشيب_ونواتش_سطر_معلومات` | `gpiod.chip.Chip.unwatch_line_info` |
| `جبيود_تشيب_معلومات_تشيب_معلومات` | `gpiod.chip_info.ChipInfo` |
| `جبيود_ريكويست_أسطر` | `gpiod.request_lines` |
| `جبيود_سطر_انحياز` | `gpiod.line.Bias` |
| `جبيود_سطر_دريف` | `gpiod.line.Drive` |
| `جبيود_سطر_ديريكتيون` | `gpiod.line.Direction` |
| `جبيود_سطر_ريكويست_سطر_ريكويست` | `gpiod.line_request.LineRequest` |
| `جبيود_سطر_ريكويست_سطر_ريكويست_اقرأ_يدج_يفينتس` | `gpiod.line_request.LineRequest.read_edge_events` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-gpiod/issues) ومعاه الكود ورسالة الخطأ.
