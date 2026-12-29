Last updated: 2026-12-08

# مكتبة eciespy

مكتبة ecies للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `ecies`.

حزمة Python: [`eciespy`](https://pypi.org/project/eciespy/). الرخصة: PSF-2.0. الريبو: [apl-eciespy](https://github.com/AmmarBasha2011/apl-eciespy).

## التثبيت

```
عمار مكتبة تحميل eciespy
```

## الاستخدام

```apl
استورد ecies
```

## الكلمات اللي بتضيفها

**54 عنصراً عربياً** (الدوال: 37، الثوابت: 17).

| الكلمة | بتقابل |
|---|---|
| `يسيس_إعداد_إعداد` | `ecies.config.Config` |
| `يسيس_ديكريبت` | `ecies.decrypt` |
| `يسيس_مفاتيح_بريفات_بريفات_مفتاح` | `ecies.keys.private.PrivateKey` |
| `يسيس_مفاتيح_بريفات_بريفات_مفتاح_إلى_صحيح` | `ecies.keys.private.PrivateKey.to_int` |
| `يسيس_مفاتيح_بريفات_بريفات_مفتاح_إلى_هيكس` | `ecies.keys.private.PrivateKey.to_hex` |
| `يسيس_مفاتيح_بريفات_بريفات_مفتاح_فروم_هيكس` | `ecies.keys.private.PrivateKey.from_hex` |
| `يسيس_مفاتيح_بريفات_بريفات_مفتاح_مولتيبلي` | `ecies.keys.private.PrivateKey.multiply` |
| `يسيس_مفاتيح_بريفات_بريفات_مفتاح_ينكابسولات` | `ecies.keys.private.PrivateKey.encapsulate` |
| `يسيس_مفاتيح_بوبليك_بوبليك_مفتاح` | `ecies.keys.public.PublicKey` |
| `يسيس_مفاتيح_بوبليك_بوبليك_مفتاح_إلى_بايتات` | `ecies.keys.public.PublicKey.to_bytes` |
| `يسيس_مفاتيح_بوبليك_بوبليك_مفتاح_إلى_هيكس` | `ecies.keys.public.PublicKey.to_hex` |
| `يسيس_مفاتيح_بوبليك_بوبليك_مفتاح_ديكابسولات` | `ecies.keys.public.PublicKey.decapsulate` |
| `يسيس_مفاتيح_بوبليك_بوبليك_مفتاح_فروم_هيكس` | `ecies.keys.public.PublicKey.from_hex` |
| `يسيس_مفاتيح_هيلبير_بايتات_إلى_صحيح` | `ecies.keys.helper.bytes_to_int` |
| `يسيس_مفاتيح_هيلبير_جلب_بوبليك_مفتاح` | `ecies.keys.helper.get_public_key` |
| `يسيس_مفاتيح_هيلبير_جلب_شاريد_بوينت` | `ecies.keys.helper.get_shared_point` |
| `يسيس_مفاتيح_هيلبير_جلب_فاليد_سيكريت` | `ecies.keys.helper.get_valid_secret` |
| `يسيس_مفاتيح_هيلبير_حشو_يث_بوبليك_مفتاح` | `ecies.keys.helper.pad_eth_public_key` |
| `يسيس_مفاتيح_هيلبير_كونفيرت_بوبليك_مفتاح` | `ecies.keys.helper.convert_public_key` |
| `يسيس_مفاتيح_هيلبير_هل_فاليد_سيكريت` | `ecies.keys.helper.is_valid_secret` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-eciespy/issues) ومعاه الكود ورسالة الخطأ.
