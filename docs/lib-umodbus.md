Last updated: 2026-12-08

# مكتبة umodbus

مكتبة umodbus للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `umodbus`.

حزمة Python: [`uModbus`](https://pypi.org/project/uModbus/). الرخصة: PSF-2.0. الريبو: [apl-umodbus](https://github.com/AmmarBasha2011/apl-umodbus).

## التثبيت

```
عمار مكتبة تحميل umodbus
```

## الاستخدام

```apl
استورد umodbus
```

## الكلمات اللي بتضيفها

**140 عنصراً عربياً** (الدوال: 121، الثوابت: 19).

| الكلمة | بتقابل |
|---|---|
| `ومودبوس_إعداد_إعداد` | `umodbus.config.Config` |
| `ومودبوس_راوت_بيانات_رول` | `umodbus.route.DataRule` |
| `ومودبوس_راوت_بيانات_رول_طابق` | `umodbus.route.DataRule.match` |
| `ومودبوس_راوت_طبّق` | `umodbus.route.Map` |
| `ومودبوس_راوت_طبّق_أضف_رول` | `umodbus.route.Map.add_rule` |
| `ومودبوس_راوت_طبّق_طابق` | `umodbus.route.Map.match` |
| `ومودبوس_سيرفير_تكب_جلب_سيرفير` | `umodbus.server.tcp.get_server` |
| `ومودبوس_سيرفير_تكب_ريكويست_هاندلير` | `umodbus.server.tcp.RequestHandler` |
| `ومودبوس_سيرفير_تكب_ريكويست_هاندلير_إنشاء_ريسبونس_ادو` | `umodbus.server.tcp.RequestHandler.create_response_adu` |
| `ومودبوس_سيرفير_تكب_ريكويست_هاندلير_جلب_ريكويست_بدو` | `umodbus.server.tcp.RequestHandler.get_request_pdu` |
| `ومودبوس_سيرفير_تكب_ريكويست_هاندلير_جلب_ميتا_بيانات` | `umodbus.server.tcp.RequestHandler.get_meta_data` |
| `ومودبوس_سيرفير_راوت` | `umodbus.server.route` |
| `ومودبوس_سيرفير_سيريال_جلب_سيرفير` | `umodbus.server.serial.get_server` |
| `ومودبوس_سيرفير_سيريال_رتو_RTU_سيرفير` | `umodbus.server.serial.rtu.RTUServer` |
| `ومودبوس_سيرفير_سيريال_رتو_RTU_سيرفير_إنشاء_ريسبونس_ادو` | `umodbus.server.serial.rtu.RTUServer.create_response_adu` |
| `ومودبوس_سيرفير_سيريال_رتو_RTU_سيرفير_بروسيس` | `umodbus.server.serial.rtu.RTUServer.process` |
| `ومودبوس_سيرفير_سيريال_رتو_RTU_سيرفير_سيرف_ونك` | `umodbus.server.serial.rtu.RTUServer.serve_once` |
| `ومودبوس_سيرفير_سيريال_رتو_جلب_حرف_حجم` | `umodbus.server.serial.rtu.get_char_size` |
| `ومودبوس_سيرفير_سيريال_مجرد_سيريال_سيرفير` | `umodbus.server.serial.AbstractSerialServer` |
| `ومودبوس_سيرفير_سيريال_مجرد_سيريال_سيرفير_بروسيس` | `umodbus.server.serial.AbstractSerialServer.process` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-umodbus/issues) ومعاه الكود ورسالة الخطأ.
