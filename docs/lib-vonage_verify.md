Last updated: 2026-12-08

# مكتبة vonage_verify

مكتبة vonage_verify للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `vonage_verify`.

حزمة Python: [`vonage-verify`](https://pypi.org/project/vonage-verify/). الرخصة: PSF-2.0. الريبو: [apl-vonage_verify](https://github.com/AmmarBasha2011/apl-vonage_verify).

## التثبيت

```
عمار مكتبة تحميل vonage_verify
```

## الاستخدام

```apl
استورد vonage_verify
```

## الكلمات اللي بتضيفها

**41 عنصراً عربياً** (الدوال: 21، الثوابت: 20).

| الكلمة | بتقابل |
|---|---|
| `فوناج_فيريفي_ريسبونسيس_بدء_فيريفيكاتيون_ريسبونس` | `vonage_verify.responses.StartVerificationResponse` |
| `فوناج_فيريفي_ريسبونسيس_تشيك_كود_ريسبونس` | `vonage_verify.responses.CheckCodeResponse` |
| `فوناج_فيريفي_ريكويستس_تشانيل` | `vonage_verify.requests.Channel` |
| `فوناج_فيريفي_ريكويستس_سمس_تشانيل` | `vonage_verify.requests.SmsChannel` |
| `فوناج_فيريفي_ريكويستس_سمس_تشانيل_تشيك_فاليد_فروم_فيلد` | `vonage_verify.requests.SmsChannel.check_valid_from_field` |
| `فوناج_فيريفي_ريكويستس_سيلينت_اوث_تشانيل` | `vonage_verify.requests.SilentAuthChannel` |
| `فوناج_فيريفي_ريكويستس_فويك_تشانيل` | `vonage_verify.requests.VoiceChannel` |
| `فوناج_فيريفي_ريكويستس_فيريفي_ريكويست` | `vonage_verify.requests.VerifyRequest` |
| `فوناج_فيريفي_ريكويستس_فيريفي_ريكويست_تشيك_سيلينت_اوث_أول_يف_بريسينت` | `vonage_verify.requests.VerifyRequest.check_silent_auth_first_if_present` |
| `فوناج_فيريفي_ريكويستس_وهاتساب_تشانيل` | `vonage_verify.requests.WhatsappChannel` |
| `فوناج_فيريفي_ريكويستس_وهاتساب_تشانيل_تشيك_فاليد_سيندير` | `vonage_verify.requests.WhatsappChannel.check_valid_sender` |
| `فوناج_فيريفي_ريكويستس_يميل_تشانيل` | `vonage_verify.requests.EmailChannel` |
| `فوناج_فيريفي_فيريفي_فيريفي` | `vonage_verify.verify.Verify` |
| `فوناج_فيريفي_فيريفي_فيريفي_بدء_فيريفيكاتيون` | `vonage_verify.verify.Verify.start_verification` |
| `فوناج_فيريفي_فيريفي_فيريفي_تريجير_التالي_وركفلو` | `vonage_verify.verify.Verify.trigger_next_workflow` |
| `فوناج_فيريفي_فيريفي_فيريفي_تشيك_كود` | `vonage_verify.verify.Verify.check_code` |
| `فوناج_فيريفي_فيريفي_فيريفي_كانسيل_فيريفيكاتيون` | `vonage_verify.verify.Verify.cancel_verification` |
| `فوناج_فيريفي_يرورس_فيريفي_خطأ` | `vonage_verify.errors.VerifyError` |
| `فوناج_فيريفي_ينومس_تشانيل_نوع` | `vonage_verify.enums.ChannelType` |
| `فوناج_فيريفي_ينومس_لغة` | `vonage_verify.enums.Locale` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-vonage_verify/issues) ومعاه الكود ورسالة الخطأ.
