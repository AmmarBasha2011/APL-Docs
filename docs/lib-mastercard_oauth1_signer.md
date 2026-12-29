Last updated: 2026-12-08

# مكتبة mastercard_oauth1_signer

مكتبة oauth1 للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `oauth1`.

حزمة Python: [`mastercard-oauth1-signer`](https://pypi.org/project/mastercard-oauth1-signer/). الرخصة: PSF-2.0. الريبو: [apl-mastercard_oauth1_signer](https://github.com/AmmarBasha2011/apl-mastercard_oauth1_signer).

## التثبيت

```
عمار مكتبة تحميل mastercard_oauth1_signer
```

## الاستخدام

```apl
استورد oauth1
```

## الكلمات اللي بتضيفها

**58 عنصراً عربياً** (الدوال: 42، الثوابت: 16).

| الكلمة | بتقابل |
|---|---|
| `وث_1_اوثينتيكاتيونوتيلس_حمّل_سيجنينج_مفتاح` | `oauth1.authenticationutils.load_signing_key` |
| `وث_1_سيجنير_O_اوث_سيجنير` | `oauth1.signer.OAuthSigner` |
| `وث_1_سيجنير_O_اوث_سيجنير_سيجن_ريكويست` | `oauth1.signer.OAuthSigner.sign_request` |
| `وث_1_سيجنير_ينتيرسيبتور_أضف_سيجنير_لير` | `oauth1.signer_interceptor.add_signer_layer` |
| `وث_1_سيجنير_ينتيرسيبتور_أضف_سيجنينج_لير` | `oauth1.signer_interceptor.add_signing_layer` |
| `وث_1_سيجنير_ينتيرسيبتور_جلب_سيجنير_لير` | `oauth1.signer_interceptor.get_signer_layer` |
| `وث_1_سيجنير_ينتيرسيبتور_جلب_سيجنينج_لير` | `oauth1.signer_interceptor.get_signing_layer` |
| `وث_1_سيجنير_ينتيرسيبتور_سيجنير_ينتيرسيبتور` | `oauth1.signer_interceptor.SignerInterceptor` |
| `وث_1_سيجنير_ينتيرسيبتور_سيجنير_ينتيرسيبتور_وث_سيجنينج` | `oauth1.signer_interceptor.SignerInterceptor.oauth_signing` |
| `وث_1_كوريوتيلس_أساس_64_ينكود` | `oauth1.coreutils.base64_encode` |
| `وث_1_كوريوتيلس_بيرسينت_ينكود` | `oauth1.coreutils.percent_encode` |
| `وث_1_كوريوتيلس_جلب_تيميستامب` | `oauth1.coreutils.get_timestamp` |
| `وث_1_كوريوتيلس_جلب_نونك` | `oauth1.coreutils.get_nonce` |
| `وث_1_كوريوتيلس_شا_256_ينكود` | `oauth1.coreutils.sha256_encode` |
| `وث_1_كوريوتيلس_نورماليز_بارامس` | `oauth1.coreutils.normalize_params` |
| `وث_1_كوريوتيلس_نورماليز_ورل` | `oauth1.coreutils.normalize_url` |
| `وث_1_كوريوتيلس_ينكود_زوج` | `oauth1.coreutils.encode_pair` |
| `وث_1_وث_O_اوث` | `oauth1.oauth.OAuth` |
| `وث_1_وث_O_اوث_باراميتيرس` | `oauth1.oauth.OAuthParameters` |
| `وث_1_وث_O_اوث_باراميتيرس_بوت` | `oauth1.oauth.OAuthParameters.put` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-mastercard_oauth1_signer/issues) ومعاه الكود ورسالة الخطأ.
