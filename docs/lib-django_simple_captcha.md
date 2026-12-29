Last updated: 2026-12-08

# مكتبة django_simple_captcha

مكتبة captcha للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `captcha`.

حزمة Python: [`django-simple-captcha`](https://pypi.org/project/django-simple-captcha/). الرخصة: PSF-2.0. الريبو: [apl-django_simple_captcha](https://github.com/AmmarBasha2011/apl-django_simple_captcha).

## التثبيت

```
عمار مكتبة تحميل django_simple_captcha
```

## الاستخدام

```apl
استورد captcha
```

## الكلمات اللي بتضيفها

**30 عنصراً عربياً** (الدوال: 26، الثوابت: 4).

| الكلمة | بتقابل |
|---|---|
| `كابتشا_اوديو_إنشاء_سيلينك` | `captcha.audio.create_silence` |
| `كابتشا_اوديو_إنشاء_نويس` | `captcha.audio.create_noise` |
| `كابتشا_اوديو_اوديو_كابتشا` | `captcha.audio.AudioCaptcha` |
| `كابتشا_اوديو_اوديو_كابتشا_إنشاء_باكجراوند_نويس` | `captcha.audio.AudioCaptcha.create_background_noise` |
| `كابتشا_اوديو_اوديو_كابتشا_إنشاء_واف_بودي` | `captcha.audio.AudioCaptcha.create_wave_body` |
| `كابتشا_اوديو_اوديو_كابتشا_اكتب` | `captcha.audio.AudioCaptcha.write` |
| `كابتشا_اوديو_اوديو_كابتشا_جينيرات` | `captcha.audio.AudioCaptcha.generate` |
| `كابتشا_اوديو_اوديو_كابتشا_حمّل` | `captcha.audio.AudioCaptcha.load` |
| `كابتشا_اوديو_اوديو_كابتشا_عشوائي` | `captcha.audio.AudioCaptcha.random` |
| `كابتشا_اوديو_باتش_واف_هيدير` | `captcha.audio.patch_wave_header` |
| `كابتشا_اوديو_تشانج_ساوند` | `captcha.audio.change_sound` |
| `كابتشا_اوديو_تشانج_سبيد` | `captcha.audio.change_speed` |
| `كابتشا_اوديو_ميكس_واف` | `captcha.audio.mix_wave` |
| `كابتشا_جلب_فيرسيون` | `captcha.get_version` |
| `كابتشا_ماناجيمينت_كوماندس_كابتشا_كلين_كوماند` | `captcha.management.commands.captcha_clean.Command` |
| `كابتشا_ماناجيمينت_كوماندس_كابتشا_كلين_كوماند_هاندل` | `captcha.management.commands.captcha_clean.Command.handle` |
| `كابتشا_ميجراتيونس_0001_ينيتيال_ميجراتيون` | `captcha.migrations.0001_initial.Migration` |
| `كابتشا_ميجراتيونس_0002_التير_كابتشاستور_يد_ميجراتيون` | `captcha.migrations.0002_alter_captchastore_id.Migration` |
| `كابتشا_يماج_عشوائي_كولور` | `captcha.image.random_color` |
| `كابتشا_يماج_يماج_كابتشا` | `captcha.image.ImageCaptcha` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-django_simple_captcha/issues) ومعاه الكود ورسالة الخطأ.
