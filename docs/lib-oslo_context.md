Last updated: 2026-12-08

# مكتبة oslo_context

مكتبة oslo_context للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `oslo_context`.

حزمة Python: [`oslo.context`](https://pypi.org/project/oslo.context/). الرخصة: PSF-2.0. الريبو: [apl-oslo_context](https://github.com/AmmarBasha2011/apl-oslo_context).

## التثبيت

```
عمار مكتبة تحميل oslo_context
```

## الاستخدام

```apl
استورد oslo_context
```

## الكلمات اللي بتضيفها

**14 عنصراً عربياً** (الدوال: 14، الثوابت: 0).

| الكلمة | بتقابل |
|---|---|
| `وسلو_كونتيكست_كونتيكست_جلب_ادمين_كونتيكست` | `oslo_context.context.get_admin_context` |
| `وسلو_كونتيكست_كونتيكست_جلب_كورينت` | `oslo_context.context.get_current` |
| `وسلو_كونتيكست_كونتيكست_جلب_كونتيكست_فروم_فونكتيون_اند_ارجس` | `oslo_context.context.get_context_from_function_and_args` |
| `وسلو_كونتيكست_كونتيكست_جينيرات_ريكويست_يد` | `oslo_context.context.generate_request_id` |
| `وسلو_كونتيكست_كونتيكست_ريكويست_كونتيكست` | `oslo_context.context.RequestContext` |
| `وسلو_كونتيكست_كونتيكست_ريكويست_كونتيكست_إلى_بوليسي_قيم` | `oslo_context.context.RequestContext.to_policy_values` |
| `وسلو_كونتيكست_كونتيكست_ريكويست_كونتيكست_إلى_قاموس` | `oslo_context.context.RequestContext.to_dict` |
| `وسلو_كونتيكست_كونتيكست_ريكويست_كونتيكست_تشيك_هل_ادمين` | `oslo_context.context.RequestContext.check_is_admin` |
| `وسلو_كونتيكست_كونتيكست_ريكويست_كونتيكست_جلب_تسجيل_قيم` | `oslo_context.context.RequestContext.get_logging_values` |
| `وسلو_كونتيكست_كونتيكست_ريكويست_كونتيكست_حدّث_ستور` | `oslo_context.context.RequestContext.update_store` |
| `وسلو_كونتيكست_كونتيكست_ريكويست_كونتيكست_ريداكتيد_انسخ` | `oslo_context.context.RequestContext.redacted_copy` |
| `وسلو_كونتيكست_كونتيكست_ريكويست_كونتيكست_فروم_قاموس` | `oslo_context.context.RequestContext.from_dict` |
| `وسلو_كونتيكست_كونتيكست_ريكويست_كونتيكست_فروم_ينفيرون` | `oslo_context.context.RequestContext.from_environ` |
| `وسلو_كونتيكست_كونتيكست_هل_وسير_كونتيكست` | `oslo_context.context.is_user_context` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-oslo_context/issues) ومعاه الكود ورسالة الخطأ.
