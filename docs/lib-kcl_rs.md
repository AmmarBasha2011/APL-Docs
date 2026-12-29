Last updated: 2026-12-08

# مكتبة kcl_rs

مكتبة kcl_rs للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `kcl_rs`.

حزمة Python: [`kcl-rs`](https://pypi.org/project/kcl-rs/). الرخصة: PSF-2.0. الريبو: [apl-kcl_rs](https://github.com/AmmarBasha2011/apl-kcl_rs).

## التثبيت

```
عمار مكتبة تحميل kcl_rs
```

## الاستخدام

```apl
استورد kcl_rs
```

## الكلمات اللي بتضيفها

**23 عنصراً عربياً** (الدوال: 22، الثوابت: 1).

| الكلمة | بتقابل |
|---|---|
| `كل_رس_بروسيس_ريكوردس_ينبوت` | `kcl_rs.ProcessRecordsInput` |
| `كل_رس_بروسيسور_ريكورد_بروسيسور_أساس` | `kcl_rs.processor.RecordProcessorBase` |
| `كل_رس_بروسيسور_ريكورد_بروسيسور_أساس_بروسيس_ريكوردس` | `kcl_rs.processor.RecordProcessorBase.process_records` |
| `كل_رس_بروسيسور_ريكورد_بروسيسور_أساس_شارد_ينديد` | `kcl_rs.processor.RecordProcessorBase.shard_ended` |
| `كل_رس_بروسيسور_ريكورد_بروسيسور_أساس_شوتدون_ريكويستيد` | `kcl_rs.processor.RecordProcessorBase.shutdown_requested` |
| `كل_رس_بروسيسور_ريكورد_بروسيسور_أساس_ليس_لوست` | `kcl_rs.processor.RecordProcessorBase.lease_lost` |
| `كل_رس_بروسيسور_ريكورد_بروسيسور_أساس_ينيتياليز` | `kcl_rs.processor.RecordProcessorBase.initialize` |
| `كل_رس_بريباريد_تشيكبوينتير` | `kcl_rs.PreparedCheckpointer` |
| `كل_رس_بريباريد_تشيكبوينتير_تشيكبوينت` | `kcl_rs.PreparedCheckpointer.checkpoint` |
| `كل_رس_تشيكبوينت_خطأ` | `kcl_rs.CheckpointError` |
| `كل_رس_تشيكبوينتير` | `kcl_rs.Checkpointer` |
| `كل_رس_تشيكبوينتير_بريبار_تشيكبوينت` | `kcl_rs.Checkpointer.prepare_checkpoint` |
| `كل_رس_تشيكبوينتير_تشيكبوينت` | `kcl_rs.Checkpointer.checkpoint` |
| `كل_رس_ريكورد` | `kcl_rs.Record` |
| `كل_رس_ستشيدولير` | `kcl_rs.Scheduler` |
| `كل_رس_ستشيدولير_بدء` | `kcl_rs.Scheduler.start` |
| `كل_رس_ستشيدولير_شغّل` | `kcl_rs.Scheduler.run` |
| `كل_رس_ستشيدولير_شوتدون` | `kcl_rs.Scheduler.shutdown` |
| `كل_رس_شارد_ينديد_ينبوت` | `kcl_rs.ShardEndedInput` |
| `كل_رس_شوتدون_ريكويستيد_ينبوت` | `kcl_rs.ShutdownRequestedInput` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-kcl_rs/issues) ومعاه الكود ورسالة الخطأ.
