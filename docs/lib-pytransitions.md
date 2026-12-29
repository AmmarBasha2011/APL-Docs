Last updated: 2026-12-08

# مكتبة pytransitions

مكتبة transitions للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `transitions`.

حزمة Python: [`pytransitions`](https://pypi.org/project/pytransitions/). الرخصة: PSF-2.0. الريبو: [apl-pytransitions](https://github.com/AmmarBasha2011/apl-pytransitions).

## التثبيت

```
عمار مكتبة تحميل pytransitions
```

## الاستخدام

```apl
استورد transitions
```

## الكلمات اللي بتضيفها

**192 عنصراً عربياً** (الدوال: 192، الثوابت: 0).

| الكلمة | بتقابل |
|---|---|
| `ترانسيتيونس_كور_ترانسيتيون` | `transitions.core.Transition` |
| `ترانسيتيونس_كور_ترانسيتيون_أضف_رد_نداء` | `transitions.core.Transition.add_callback` |
| `ترانسيتيونس_كور_ترانسيتيون_يكسيكوت` | `transitions.core.Transition.execute` |
| `ترانسيتيونس_كور_حالة` | `transitions.core.State` |
| `ترانسيتيونس_كور_حالة_أضف_رد_نداء` | `transitions.core.State.add_callback` |
| `ترانسيتيونس_كور_حالة_يكسيت` | `transitions.core.State.exit` |
| `ترانسيتيونس_كور_حالة_ينتير` | `transitions.core.State.enter` |
| `ترانسيتيونس_كور_شرط` | `transitions.core.Condition` |
| `ترانسيتيونس_كور_شرط_تشيك` | `transitions.core.Condition.check` |
| `ترانسيتيونس_كور_ليستيفي` | `transitions.core.listify` |
| `ترانسيتيونس_كور_ماتشين` | `transitions.core.Machine` |
| `ترانسيتيونس_كور_ماتشين_أضف_ترانسيتيون` | `transitions.core.Machine.add_transition` |
| `ترانسيتيونس_كور_ماتشين_أضف_ترانسيتيونس` | `transitions.core.Machine.add_transitions` |
| `ترانسيتيونس_كور_ماتشين_أضف_حالة` | `transitions.core.Machine.add_state` |
| `ترانسيتيونس_كور_ماتشين_أضف_ستاتيس` | `transitions.core.Machine.add_states` |
| `ترانسيتيونس_كور_ماتشين_أضف_موديل` | `transitions.core.Machine.add_model` |
| `ترانسيتيونس_كور_ماتشين_أضف_ورديريد_ترانسيتيونس` | `transitions.core.Machine.add_ordered_transitions` |
| `ترانسيتيونس_كور_ماتشين_احذف_ترانسيتيون` | `transitions.core.Machine.remove_transition` |
| `ترانسيتيونس_كور_ماتشين_احذف_موديل` | `transitions.core.Machine.remove_model` |
| `ترانسيتيونس_كور_ماتشين_جلب_ترانسيتيونس` | `transitions.core.Machine.get_transitions` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-pytransitions/issues) ومعاه الكود ورسالة الخطأ.
