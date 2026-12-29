Last updated: 2026-12-08

# مكتبة fschat

مكتبة fastchat للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `fastchat`.

حزمة Python: [`fschat`](https://pypi.org/project/fschat/). الرخصة: PSF-2.0. الريبو: [apl-fschat](https://github.com/AmmarBasha2011/apl-fschat).

## التثبيت

```
عمار مكتبة تحميل fschat
```

## الاستخدام

```apl
استورد fastchat
```

## الكلمات اللي بتضيفها

**249 عنصراً عربياً** (الدوال: 186، الثوابت: 63).

| الكلمة | بتقابل |
|---|---|
| `فاستشات_بيانات_جلب_إحصاءات_توكينيز_داتاسيت` | `fastchat.data.get_stats.tokenize_dataset` |
| `فاستشات_بيانات_جلب_إحصاءات_توكينيز_واحد_عينة` | `fastchat.data.get_stats.tokenize_one_sample` |
| `فاستشات_بيانات_جلب_إحصاءات_كومبوت_إحصاءات` | `fastchat.data.get_stats.compute_stats` |
| `فاستشات_بيانات_صفّي_ورونج_فورمات_شاولد_سكيب` | `fastchat.data.filter_wrong_format.should_skip` |
| `فاستشات_بيانات_قسّم_لونج_كونفيرساتيون_صفّي_ينفاليد_روليس` | `fastchat.data.split_long_conversation.filter_invalid_roles` |
| `فاستشات_بيانات_قسّم_لونج_كونفيرساتيون_قسّم_كل` | `fastchat.data.split_long_conversation.split_all` |
| `فاستشات_بيانات_قسّم_لونج_كونفيرساتيون_قسّم_واحد_عينة` | `fastchat.data.split_long_conversation.split_one_sample` |
| `فاستشات_بيانات_قسّم_لونج_كونفيرساتيون_ماك_عينة` | `fastchat.data.split_long_conversation.make_sample` |
| `فاستشات_بيانات_قسّم_لونج_كونفيرساتيون_مين` | `fastchat.data.split_long_conversation.main` |
| `فاستشات_بيانات_قسّم_لونج_كونفيرساتيون_وركير` | `fastchat.data.split_long_conversation.worker` |
| `فاستشات_بيانات_كلين_شاريجبت_ريفورمات_كود` | `fastchat.data.clean_sharegpt.reformat_code` |
| `فاستشات_بيانات_كلين_شاريجبت_كلين_هتمل_كل` | `fastchat.data.clean_sharegpt.clean_html_all` |
| `فاستشات_بيانات_كلين_شاريجبت_كلين_هتمل_واحد_عينة` | `fastchat.data.clean_sharegpt.clean_html_one_sample` |
| `فاستشات_بيانات_كلين_شاريجبت_مين` | `fastchat.data.clean_sharegpt.main` |
| `فاستشات_بيانات_كلين_شاريجبت_هتمل_إلى_ماركدون` | `fastchat.data.clean_sharegpt.html_to_markdown` |
| `فاستشات_بيانات_كلين_شاريجبت_يحتوي_بلوكيد_كلمات` | `fastchat.data.clean_sharegpt.contain_blocked_words` |
| `فاستشات_بيانات_هاردكوديد_كويستيونس_يدينتيتي_كويستيونس` | `fastchat.data.hardcoded_questions.identity_questions` |
| `فاستشات_بيانات_وبتيونال_ريبلاك_ريبلاك` | `fastchat.data.optional_replace.replace` |
| `فاستشات_بيانات_وبتيونال_ريبلاك_ريبلاك_سبيسيال_توكينس` | `fastchat.data.optional_replace.replace_special_tokens` |
| `فاستشات_سيرف_أساس_موديل_وركير_أساس_موديل_وركير` | `fastchat.serve.base_model_worker.BaseModelWorker` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-fschat/issues) ومعاه الكود ورسالة الخطأ.
