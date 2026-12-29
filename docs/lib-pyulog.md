Last updated: 2026-12-08

# مكتبة pyulog

مكتبة pyulog للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pyulog`.

حزمة Python: [`pyulog`](https://pypi.org/project/pyulog/). الرخصة: PSF-2.0. الريبو: [apl-pyulog](https://github.com/AmmarBasha2011/apl-pyulog).

## التثبيت

```
عمار مكتبة تحميل pyulog
```

## الاستخدام

```apl
استورد pyulog
```

## الكلمات اللي بتضيفها

**90 عنصراً عربياً** (الدوال: 73، الثوابت: 17).

| الكلمة | بتقابل |
|---|---|
| `بيولوج_بارامس_جلب_ديفاولتس` | `pyulog.params.get_defaults` |
| `بيولوج_بارامس_مين` | `pyulog.params.main` |
| `بيولوج_بكس_4_PX_4_U_سجل` | `pyulog.px4.PX4ULog` |
| `بيولوج_بكس_4_PX_4_U_سجل_أضف_رول_بيتش_ياو` | `pyulog.px4.PX4ULog.add_roll_pitch_yaw` |
| `بيولوج_بكس_4_PX_4_U_سجل_جلب_كونفيجوريد_رك_ينبوت_ناميس` | `pyulog.px4.PX4ULog.get_configured_rc_input_names` |
| `بيولوج_بكس_4_PX_4_U_سجل_جلب_ماف_نوع` | `pyulog.px4.PX4ULog.get_mav_type` |
| `بيولوج_بكس_4_PX_4_U_سجل_جلب_يستيماتور` | `pyulog.px4.PX4ULog.get_estimator` |
| `بيولوج_بكس_4_يفينتس_PX_4_يفينتس` | `pyulog.px4_events.PX4Events` |
| `بيولوج_بكس_4_يفينتس_PX_4_يفينتس_جلب_لوجيد_يفينتس` | `pyulog.px4_events.PX4Events.get_logged_events` |
| `بيولوج_بكس_4_يفينتس_PX_4_يفينتس_ضبط_افتراضي_جسون_ديفينيتيونس_كب` | `pyulog.px4_events.PX4Events.set_default_json_definitions_cb` |
| `بيولوج_دب_داتاباس_U_سجل` | `pyulog.db.DatabaseULog` |
| `بيولوج_دب_داتاباس_U_سجل_احذف` | `pyulog.db.DatabaseULog.delete` |
| `بيولوج_دب_داتاباس_U_سجل_اكتب_ولوج` | `pyulog.db.DatabaseULog.write_ulog` |
| `بيولوج_دب_داتاباس_U_سجل_بريماري_مفتاح_فروم_شا_256_مجموع` | `pyulog.db.DatabaseULog.primary_key_from_sha256sum` |
| `بيولوج_دب_داتاباس_U_سجل_جلب_داتاسيت` | `pyulog.db.DatabaseULog.get_dataset` |
| `بيولوج_دب_داتاباس_U_سجل_جلب_دب_هاندل` | `pyulog.db.DatabaseULog.get_db_handle` |
| `بيولوج_دب_داتاباس_U_سجل_حمّل` | `pyulog.db.DatabaseULog.load` |
| `بيولوج_دب_داتاباس_U_سجل_ساف` | `pyulog.db.DatabaseULog.save` |
| `بيولوج_دب_داتاباس_U_سجل_كالك_شا_256_مجموع` | `pyulog.db.DatabaseULog.calc_sha256sum` |
| `بيولوج_دب_داتاباس_U_سجل_يكسيستس_ين_دب` | `pyulog.db.DatabaseULog.exists_in_db` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-pyulog/issues) ومعاه الكود ورسالة الخطأ.
