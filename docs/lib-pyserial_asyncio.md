Last updated: 2026-12-08

# مكتبة pyserial_asyncio

مكتبة serial_asyncio للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `serial_asyncio`.

حزمة Python: [`pyserial-asyncio`](https://pypi.org/project/pyserial-asyncio/). الرخصة: PSF-2.0. الريبو: [apl-pyserial_asyncio](https://github.com/AmmarBasha2011/apl-pyserial_asyncio).

## التثبيت

```
عمار مكتبة تحميل pyserial_asyncio
```

## الاستخدام

```apl
استورد serial_asyncio
```

## الكلمات اللي بتضيفها

**16 عنصراً عربياً** (الدوال: 16، الثوابت: 0).

| الكلمة | بتقابل |
|---|---|
| `سيريال_اسينسيو_إنشاء_سيريال_كونيكتيون` | `serial_asyncio.create_serial_connection` |
| `سيريال_اسينسيو_افتح_سيريال_كونيكتيون` | `serial_asyncio.open_serial_connection` |
| `سيريال_اسينسيو_سيريال_ترانسبورت` | `serial_asyncio.SerialTransport` |
| `سيريال_اسينسيو_سيريال_ترانسبورت_أغلق` | `serial_asyncio.SerialTransport.close` |
| `سيريال_اسينسيو_سيريال_ترانسبورت_ابورت` | `serial_asyncio.SerialTransport.abort` |
| `سيريال_اسينسيو_سيريال_ترانسبورت_اكتب` | `serial_asyncio.SerialTransport.write` |
| `سيريال_اسينسيو_سيريال_ترانسبورت_اكتب_يوف` | `serial_asyncio.SerialTransport.write_eof` |
| `سيريال_اسينسيو_سيريال_ترانسبورت_باوس_ريدينج` | `serial_asyncio.SerialTransport.pause_reading` |
| `سيريال_اسينسيو_سيريال_ترانسبورت_جلب_اكتب_بوفير_حجم` | `serial_asyncio.SerialTransport.get_write_buffer_size` |
| `سيريال_اسينسيو_سيريال_ترانسبورت_جلب_يكسترا_معلومات` | `serial_asyncio.SerialTransport.get_extra_info` |
| `سيريال_اسينسيو_سيريال_ترانسبورت_ريسوم_ريدينج` | `serial_asyncio.SerialTransport.resume_reading` |
| `سيريال_اسينسيو_سيريال_ترانسبورت_ضبط_اكتب_بوفير_ليميتس` | `serial_asyncio.SerialTransport.set_write_buffer_limits` |
| `سيريال_اسينسيو_سيريال_ترانسبورت_فلوش` | `serial_asyncio.SerialTransport.flush` |
| `سيريال_اسينسيو_سيريال_ترانسبورت_كان_اكتب_يوف` | `serial_asyncio.SerialTransport.can_write_eof` |
| `سيريال_اسينسيو_سيريال_ترانسبورت_هل_كلوسينج` | `serial_asyncio.SerialTransport.is_closing` |
| `سيريال_اسينسيو_كونيكتيون_فور_سيريال` | `serial_asyncio.connection_for_serial` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-pyserial_asyncio/issues) ومعاه الكود ورسالة الخطأ.
