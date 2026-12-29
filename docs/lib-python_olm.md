Last updated: 2026-12-08

# مكتبة python_olm

مكتبة olm للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `olm`.

حزمة Python: [`python-olm`](https://pypi.org/project/python-olm/). الرخصة: PSF-2.0. الريبو: [apl-python_olm](https://github.com/AmmarBasha2011/apl-python_olm).

## التثبيت

```
عمار مكتبة تحميل python_olm
```

## الاستخدام

```apl
استورد olm
```

## الكلمات اللي بتضيفها

**57 عنصراً عربياً** (الدوال: 57، الثوابت: 0).

| الكلمة | بتقابل |
|---|---|
| `ولم_اكاونت_اكاونت` | `olm.account.Account` |
| `ولم_اكاونت_اكاونت_احذف_واحد_وقت_مفاتيح` | `olm.account.Account.remove_one_time_keys` |
| `ولم_اكاونت_اكاونت_بيكل` | `olm.account.Account.pickle` |
| `ولم_اكاونت_اكاونت_جينيرات_فالباك_مفتاح` | `olm.account.Account.generate_fallback_key` |
| `ولم_اكاونت_اكاونت_جينيرات_واحد_وقت_مفاتيح` | `olm.account.Account.generate_one_time_keys` |
| `ولم_اكاونت_اكاونت_سيجن` | `olm.account.Account.sign` |
| `ولم_اكاونت_اكاونت_فروم_بيكل` | `olm.account.Account.from_pickle` |
| `ولم_اكاونت_اكاونت_فورجيت_ولد_فالباك_مفتاح` | `olm.account.Account.forget_old_fallback_key` |
| `ولم_اكاونت_اكاونت_مارك_مفاتيح_اس_بوبليشيد` | `olm.account.Account.mark_keys_as_published` |
| `ولم_اكاونت_ولم_اكاونت_خطأ` | `olm.account.OlmAccountError` |
| `ولم_بك_بك_ديكريبتيون` | `olm.pk.PkDecryption` |
| `ولم_بك_بك_ديكريبتيون_بيكل` | `olm.pk.PkDecryption.pickle` |
| `ولم_بك_بك_ديكريبتيون_خطأ` | `olm.pk.PkDecryptionError` |
| `ولم_بك_بك_ديكريبتيون_ديكريبت` | `olm.pk.PkDecryption.decrypt` |
| `ولم_بك_بك_ديكريبتيون_فروم_بيكل` | `olm.pk.PkDecryption.from_pickle` |
| `ولم_بك_بك_سيجنينج` | `olm.pk.PkSigning` |
| `ولم_بك_بك_سيجنينج_جينيرات_سيد` | `olm.pk.PkSigning.generate_seed` |
| `ولم_بك_بك_سيجنينج_خطأ` | `olm.pk.PkSigningError` |
| `ولم_بك_بك_سيجنينج_سيجن` | `olm.pk.PkSigning.sign` |
| `ولم_بك_بك_ميساج` | `olm.pk.PkMessage` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-python_olm/issues) ومعاه الكود ورسالة الخطأ.
