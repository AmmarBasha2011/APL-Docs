Last updated: 2026-12-08

# مكتبة infi_instruct

مكتبة infi للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `infi`.

حزمة Python: [`infi.instruct`](https://pypi.org/project/infi.instruct/). الرخصة: PSF-2.0. الريبو: [apl-infi_instruct](https://github.com/AmmarBasha2011/apl-infi_instruct).

## التثبيت

```
عمار مكتبة تحميل infi_instruct
```

## الاستخدام

```apl
استورد infi
```

## الكلمات اللي بتضيفها

**101 عنصراً عربياً** (الدوال: 100، الثوابت: 1).

| الكلمة | بتقابل |
|---|---|
| `ينفي_بيوتيلس_إعادة_محاولة_أبداً_إعادة_محاولة_ستراتيجي` | `infi.pyutils.retry.NeverRetryStrategy` |
| `ينفي_بيوتيلس_إعادة_محاولة_أبداً_إعادة_محاولة_ستراتيجي_عند_خطأ` | `infi.pyutils.retry.NeverRetryStrategy.on_error` |
| `ينفي_بيوتيلس_إعادة_محاولة_أي_إعادة_محاولة_ستراتيجي` | `infi.pyutils.retry.AnyRetryStrategy` |
| `ينفي_بيوتيلس_إعادة_محاولة_أي_إعادة_محاولة_ستراتيجي_عند_خطأ` | `infi.pyutils.retry.AnyRetryStrategy.on_error` |
| `ينفي_بيوتيلس_إعادة_محاولة_أي_إعادة_محاولة_ستراتيجي_عند_سوكسيس` | `infi.pyutils.retry.AnyRetryStrategy.on_success` |
| `ينفي_بيوتيلس_إعادة_محاولة_إعادة_محاولة_ديليجات_إلى_سيلف` | `infi.pyutils.retry.RetryDelegateToSelf` |
| `ينفي_بيوتيلس_إعادة_محاولة_إعادة_محاولة_ديليجات_إلى_سيلف_عند_خطأ` | `infi.pyutils.retry.RetryDelegateToSelf.on_error` |
| `ينفي_بيوتيلس_إعادة_محاولة_إعادة_محاولة_ديليجات_إلى_سيلف_عند_سوكسيس` | `infi.pyutils.retry.RetryDelegateToSelf.on_success` |
| `ينفي_بيوتيلس_إعادة_محاولة_إعادة_محاولة_ستراتيجي` | `infi.pyutils.retry.RetryStrategy` |
| `ينفي_بيوتيلس_إعادة_محاولة_إعادة_محاولة_ستراتيجي_عند_خطأ` | `infi.pyutils.retry.RetryStrategy.on_error` |
| `ينفي_بيوتيلس_إعادة_محاولة_إعادة_محاولة_ستراتيجي_عند_سوكسيس` | `infi.pyutils.retry.RetryStrategy.on_success` |
| `ينفي_بيوتيلس_إعادة_محاولة_إعادة_محاولة_فونك` | `infi.pyutils.retry.retry_func` |
| `ينفي_بيوتيلس_إعادة_محاولة_إعادة_محاولة_فونك_عند` | `infi.pyutils.retry.retry_func_on` |
| `ينفي_بيوتيلس_إعادة_محاولة_إعادة_محاولة_فونك_يكسيبت_فور` | `infi.pyutils.retry.retry_func_except_for` |
| `ينفي_بيوتيلس_إعادة_محاولة_إعادة_محاولة_ميثود` | `infi.pyutils.retry.retry_method` |
| `ينفي_بيوتيلس_إعادة_محاولة_انتظار_اند_إعادة_محاولة_ستراتيجي` | `infi.pyutils.retry.WaitAndRetryStrategy` |
| `ينفي_بيوتيلس_إعادة_محاولة_انتظار_اند_إعادة_محاولة_ستراتيجي_عند_خطأ` | `infi.pyutils.retry.WaitAndRetryStrategy.on_error` |
| `ينفي_بيوتيلس_إعادة_محاولة_انتظار_اند_إعادة_محاولة_ستراتيجي_عند_سوكسيس` | `infi.pyutils.retry.WaitAndRetryStrategy.on_success` |
| `ينفي_بيوتيلس_إعادة_محاولة_بيناري_أسّي_تأخير_إعادة_محاولة_ستراتيجي` | `infi.pyutils.retry.BinaryExponentialDelayRetryStrategy` |
| `ينفي_بيوتيلس_إعادة_محاولة_بيناري_أسّي_تأخير_إعادة_محاولة_ستراتيجي_عند_خطأ` | `infi.pyutils.retry.BinaryExponentialDelayRetryStrategy.on_error` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-infi_instruct/issues) ومعاه الكود ورسالة الخطأ.
