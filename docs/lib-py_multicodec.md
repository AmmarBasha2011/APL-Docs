Last updated: 2026-12-08

# مكتبة py_multicodec

مكتبة multicodec للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `multicodec`.

حزمة Python: [`py-multicodec`](https://pypi.org/project/py-multicodec/). الرخصة: PSF-2.0. الريبو: [apl-py_multicodec](https://github.com/AmmarBasha2011/apl-py_multicodec).

## التثبيت

```
عمار مكتبة تحميل py_multicodec
```

## الاستخدام

```apl
استورد multicodec
```

## الكلمات اللي بتضيفها

**34 عنصراً عربياً** (الدوال: 30، الثوابت: 4).

| الكلمة | بتقابل |
|---|---|
| `مولتيكوديك_سيرياليزاتيون_JSON_كوديك` | `multicodec.serialization.JSONCodec` |
| `مولتيكوديك_سيرياليزاتيون_جلب_ريجيستيريد_كوديك` | `multicodec.serialization.get_registered_codec` |
| `مولتيكوديك_سيرياليزاتيون_ديكود` | `multicodec.serialization.decode` |
| `مولتيكوديك_سيرياليزاتيون_راو_كوديك` | `multicodec.serialization.RawCodec` |
| `مولتيكوديك_سيرياليزاتيون_ريجيستير_كوديك` | `multicodec.serialization.register_codec` |
| `مولتيكوديك_سيرياليزاتيون_قائمة_ريجيستيريد_كوديكس` | `multicodec.serialization.list_registered_codecs` |
| `مولتيكوديك_سيرياليزاتيون_كوديك` | `multicodec.serialization.Codec` |
| `مولتيكوديك_سيرياليزاتيون_كوديك_ديكود` | `multicodec.serialization.Codec.decode` |
| `مولتيكوديك_سيرياليزاتيون_كوديك_ديكود_راو` | `multicodec.serialization.Codec.decode_raw` |
| `مولتيكوديك_سيرياليزاتيون_كوديك_ينكود` | `multicodec.serialization.Codec.encode` |
| `مولتيكوديك_سيرياليزاتيون_هل_كوديك_ريجيستيريد` | `multicodec.serialization.is_codec_registered` |
| `مولتيكوديك_سيرياليزاتيون_ونريجيستير_كوديك` | `multicodec.serialization.unregister_codec` |
| `مولتيكوديك_سيرياليزاتيون_ينكود` | `multicodec.serialization.encode` |
| `مولتيكوديك_كود_كنون_كوديس` | `multicodec.code.known_codes` |
| `مولتيكوديك_كود_كود` | `multicodec.code.Code` |
| `مولتيكوديك_كود_كود_تاج` | `multicodec.code.Code.tag` |
| `مولتيكوديك_كود_كود_ضبط` | `multicodec.code.Code.set` |
| `مولتيكوديك_كود_كود_فروم_نص` | `multicodec.code.Code.from_string` |
| `مولتيكوديك_كود_هل_ريسيرفيد` | `multicodec.code.is_reserved` |
| `مولتيكوديك_مولتيكوديك_أضف_بريفيكس` | `multicodec.multicodec.add_prefix` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-py_multicodec/issues) ومعاه الكود ورسالة الخطأ.
