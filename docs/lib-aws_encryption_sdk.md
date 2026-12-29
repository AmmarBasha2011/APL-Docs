Last updated: 2026-12-08

# مكتبة aws_encryption_sdk

مكتبة aws_encryption_sdk للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `aws_encryption_sdk`.

حزمة Python: [`aws-encryption-sdk`](https://pypi.org/project/aws-encryption-sdk/). الرخصة: PSF-2.0. الريبو: [apl-aws_encryption_sdk](https://github.com/AmmarBasha2011/apl-aws_encryption_sdk).

## التثبيت

```
عمار مكتبة تحميل aws_encryption_sdk
```

## الاستخدام

```apl
استورد aws_encryption_sdk
```

## الكلمات اللي بتضيفها

**258 عنصراً عربياً** (الدوال: 232، الثوابت: 26).

| الكلمة | بتقابل |
|---|---|
| `اوس_ينكريبتيون_سدك_ستروكتوريس_بيانات_مفتاح` | `aws_encryption_sdk.structures.DataKey` |
| `اوس_ينكريبتيون_سدك_ستروكتوريس_راو_بيانات_مفتاح` | `aws_encryption_sdk.structures.RawDataKey` |
| `اوس_ينكريبتيون_سدك_ستروكتوريس_ماستير_مفتاح_معلومات` | `aws_encryption_sdk.structures.MasterKeyInfo` |
| `اوس_ينكريبتيون_سدك_ستروكتوريس_ميساج_هيدير` | `aws_encryption_sdk.structures.MessageHeader` |
| `اوس_ينكريبتيون_سدك_ستروكتوريس_ينكريبتيد_بيانات_مفتاح` | `aws_encryption_sdk.structures.EncryptedDataKey` |
| `اوس_ينكريبتيون_سدك_ستريمينج_كلينت_تدفق_ديكريبتور` | `aws_encryption_sdk.streaming_client.StreamDecryptor` |
| `اوس_ينكريبتيون_سدك_ستريمينج_كلينت_تدفق_ديكريبتور_أغلق` | `aws_encryption_sdk.streaming_client.StreamDecryptor.close` |
| `اوس_ينكريبتيون_سدك_ستريمينج_كلينت_تدفق_ينكريبتور` | `aws_encryption_sdk.streaming_client.StreamEncryptor` |
| `اوس_ينكريبتيون_سدك_ستريمينج_كلينت_تدفق_ينكريبتور_أغلق` | `aws_encryption_sdk.streaming_client.StreamEncryptor.close` |
| `اوس_ينكريبتيون_سدك_ستريمينج_كلينت_تدفق_ينكريبتور_جينيرات_هيدير` | `aws_encryption_sdk.streaming_client.StreamEncryptor.generate_header` |
| `اوس_ينكريبتيون_سدك_ستريمينج_كلينت_تدفق_ينكريبتور_سيفيرتيكست_طول` | `aws_encryption_sdk.streaming_client.StreamEncryptor.ciphertext_length` |
| `اوس_ينكريبتيون_سدك_ستريمينج_كلينت_ديكريبتور_إعداد` | `aws_encryption_sdk.streaming_client.DecryptorConfig` |
| `اوس_ينكريبتيون_سدك_ستريمينج_كلينت_ينكريبتور_إعداد` | `aws_encryption_sdk.streaming_client.EncryptorConfig` |
| `اوس_ينكريبتيون_سدك_كاتشيس_أساس_كريبتو_ماتيريالس_ذاكرة_مؤقتة` | `aws_encryption_sdk.caches.base.CryptoMaterialsCache` |
| `اوس_ينكريبتيون_سدك_كاتشيس_أساس_كريبتو_ماتيريالس_ذاكرة_مؤقتة_بوت_ديكريبتيون_ماتيريالس` | `aws_encryption_sdk.caches.base.CryptoMaterialsCache.put_decryption_materials` |
| `اوس_ينكريبتيون_سدك_كاتشيس_أساس_كريبتو_ماتيريالس_ذاكرة_مؤقتة_بوت_ينكريبتيون_ماتيريالس` | `aws_encryption_sdk.caches.base.CryptoMaterialsCache.put_encryption_materials` |
| `اوس_ينكريبتيون_سدك_كاتشيس_أساس_كريبتو_ماتيريالس_ذاكرة_مؤقتة_جلب_ديكريبتيون_ماتيريالس` | `aws_encryption_sdk.caches.base.CryptoMaterialsCache.get_decryption_materials` |
| `اوس_ينكريبتيون_سدك_كاتشيس_أساس_كريبتو_ماتيريالس_ذاكرة_مؤقتة_جلب_ينكريبتيون_ماتيريالس` | `aws_encryption_sdk.caches.base.CryptoMaterialsCache.get_encryption_materials` |
| `اوس_ينكريبتيون_سدك_كاتشيس_بويلد_ديكريبتيون_ماتيريالس_ذاكرة_مؤقتة_مفتاح` | `aws_encryption_sdk.caches.build_decryption_materials_cache_key` |
| `اوس_ينكريبتيون_سدك_كاتشيس_بويلد_ينكريبتيون_ماتيريالس_ذاكرة_مؤقتة_مفتاح` | `aws_encryption_sdk.caches.build_encryption_materials_cache_key` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-aws_encryption_sdk/issues) ومعاه الكود ورسالة الخطأ.
