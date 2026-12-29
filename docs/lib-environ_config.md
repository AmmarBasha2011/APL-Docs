Last updated: 2026-12-08

# مكتبة environ_config

مكتبة environ للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `environ`.

حزمة Python: [`environ-config`](https://pypi.org/project/environ-config/). الرخصة: PSF-2.0. الريبو: [apl-environ_config](https://github.com/AmmarBasha2011/apl-environ_config).

## التثبيت

```
عمار مكتبة تحميل environ_config
```

## الاستخدام

```apl
استورد environ
```

## الكلمات اللي بتضيفها

**8 عنصراً عربياً** (الدوال: 7، الثوابت: 1).

| الكلمة | بتقابل |
|---|---|
| `ينفيرون_سيكريتس_اوسم_سيكريتس_ماناجير_سيكريتس` | `environ.secrets.awssm.SecretsManagerSecrets` |
| `ينفيرون_سيكريتس_اوسم_سيكريتس_ماناجير_سيكريتس_سيكريت` | `environ.secrets.awssm.SecretsManagerSecrets.secret` |
| `ينفيرون_سيكريتس_اوسم_كونفيرت_سيكريت` | `environ.secrets.awssm.convert_secret` |
| `ينفيرون_يكسيبتيونس_إعداد_خطأ` | `environ.exceptions.ConfigError` |
| `ينفيرون_يكسيبتيونس_ميسينج_سيكريت_خطأ` | `environ.exceptions.MissingSecretError` |
| `ينفيرون_يكسيبتيونس_ميسينج_سيكريت_يمبليمينتاتيون_خطأ` | `environ.exceptions.MissingSecretImplementationError` |
| `ينفيرون_يكسيبتيونس_ميسينج_ينف_قيمة_خطأ` | `environ.exceptions.MissingEnvValueError` |
| `ينفيرون_سيكريتس_اوسم_CNF_KEY` | `environ.secrets.awssm.CNF_KEY` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-environ_config/issues) ومعاه الكود ورسالة الخطأ.
