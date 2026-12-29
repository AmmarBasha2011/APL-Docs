Last updated: 2026-12-08

# مكتبة gmssl

مكتبة gmssl للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `gmssl`.

حزمة Python: [`gmssl`](https://pypi.org/project/gmssl/). الرخصة: PSF-2.0. الريبو: [apl-gmssl](https://github.com/AmmarBasha2011/apl-gmssl).

## التثبيت

```
عمار مكتبة تحميل gmssl
```

## الاستخدام

```apl
استورد gmssl
```

## الكلمات اللي بتضيفها

**23 عنصراً عربياً** (الدوال: 19، الثوابت: 4).

| الكلمة | بتقابل |
|---|---|
| `جمسل_سم_2_كريبت_SM_2` | `gmssl.sm2.CryptSM2` |
| `جمسل_سم_2_كريبت_SM_2_ديكريبت` | `gmssl.sm2.CryptSM2.decrypt` |
| `جمسل_سم_2_كريبت_SM_2_سيجن` | `gmssl.sm2.CryptSM2.sign` |
| `جمسل_سم_2_كريبت_SM_2_سيجن_ويث_سم_3` | `gmssl.sm2.CryptSM2.sign_with_sm3` |
| `جمسل_سم_2_كريبت_SM_2_فيريفي` | `gmssl.sm2.CryptSM2.verify` |
| `جمسل_سم_2_كريبت_SM_2_فيريفي_ويث_سم_3` | `gmssl.sm2.CryptSM2.verify_with_sm3` |
| `جمسل_سم_2_كريبت_SM_2_ينكريبت` | `gmssl.sm2.CryptSM2.encrypt` |
| `جمسل_سم_3_سم_3_ب_0` | `gmssl.sm3.sm3_p_0` |
| `جمسل_سم_3_سم_3_ب_1` | `gmssl.sm3.sm3_p_1` |
| `جمسل_سم_3_سم_3_ج_ج` | `gmssl.sm3.sm3_gg_j` |
| `جمسل_سم_3_سم_3_ف_ج` | `gmssl.sm3.sm3_ff_j` |
| `جمسل_سم_3_سم_3_كدف` | `gmssl.sm3.sm3_kdf` |
| `جمسل_سم_3_سم_3_كف` | `gmssl.sm3.sm3_cf` |
| `جمسل_سم_3_سم_3_هاش` | `gmssl.sm3.sm3_hash` |
| `جمسل_سم_4_كريبت_SM_4` | `gmssl.sm4.CryptSM4` |
| `جمسل_سم_4_كريبت_SM_4_ضبط_مفتاح` | `gmssl.sm4.CryptSM4.set_key` |
| `جمسل_سم_4_كريبت_SM_4_كريبت_كبك` | `gmssl.sm4.CryptSM4.crypt_cbc` |
| `جمسل_سم_4_كريبت_SM_4_كريبت_يكب` | `gmssl.sm4.CryptSM4.crypt_ecb` |
| `جمسل_سم_4_كريبت_SM_4_واحد_راوند` | `gmssl.sm4.CryptSM4.one_round` |
| `جمسل_سم_4_PKCS7` | `gmssl.sm4.PKCS7` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-gmssl/issues) ومعاه الكود ورسالة الخطأ.
