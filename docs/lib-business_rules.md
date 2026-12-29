Last updated: 2026-12-08

# مكتبة business_rules

مكتبة business_rules للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `business_rules`.

حزمة Python: [`business-rules`](https://pypi.org/project/business-rules/). الرخصة: PSF-2.0. الريبو: [apl-business_rules](https://github.com/AmmarBasha2011/apl-business_rules).

## التثبيت

```
عمار مكتبة تحميل business_rules
```

## الاستخدام

```apl
استورد business_rules
```

## الكلمات اللي بتضيفها

**60 عنصراً عربياً** (الدوال: 49، الثوابت: 11).

| الكلمة | بتقابل |
|---|---|
| `بوسينيس_روليس_اكتيونس_أساس_اكتيونس` | `business_rules.actions.BaseActions` |
| `بوسينيس_روليس_اكتيونس_أساس_اكتيونس_جلب_كل_اكتيونس` | `business_rules.actions.BaseActions.get_all_actions` |
| `بوسينيس_روليس_اكتيونس_رول_اكتيون` | `business_rules.actions.rule_action` |
| `بوسينيس_روليس_فاريابليس_أساس_فاريابليس` | `business_rules.variables.BaseVariables` |
| `بوسينيس_روليس_فاريابليس_أساس_فاريابليس_جلب_كل_فاريابليس` | `business_rules.variables.BaseVariables.get_all_variables` |
| `بوسينيس_روليس_فاريابليس_بولين_رول_فاريابل` | `business_rules.variables.boolean_rule_variable` |
| `بوسينيس_روليس_فاريابليس_رول_فاريابل` | `business_rules.variables.rule_variable` |
| `بوسينيس_روليس_فاريابليس_سيليكت_رول_فاريابل` | `business_rules.variables.select_rule_variable` |
| `بوسينيس_روليس_فاريابليس_سيليكت_مولتيبل_رول_فاريابل` | `business_rules.variables.select_multiple_rule_variable` |
| `بوسينيس_روليس_فاريابليس_نص_رول_فاريابل` | `business_rules.variables.string_rule_variable` |
| `بوسينيس_روليس_فاريابليس_نوميريك_رول_فاريابل` | `business_rules.variables.numeric_rule_variable` |
| `بوسينيس_روليس_وبيراتورس_أساس_نوع` | `business_rules.operators.BaseType` |
| `بوسينيس_روليس_وبيراتورس_أساس_نوع_جلب_كل_وبيراتورس` | `business_rules.operators.BaseType.get_all_operators` |
| `بوسينيس_روليس_وبيراتورس_بولين_نوع` | `business_rules.operators.BooleanType` |
| `بوسينيس_روليس_وبيراتورس_بولين_نوع_هل_خطأ` | `business_rules.operators.BooleanType.is_false` |
| `بوسينيس_روليس_وبيراتورس_بولين_نوع_هل_صحيح` | `business_rules.operators.BooleanType.is_true` |
| `بوسينيس_روليس_وبيراتورس_سيليكت_مولتيبل_نوع` | `business_rules.operators.SelectMultipleType` |
| `بوسينيس_روليس_وبيراتورس_سيليكت_مولتيبل_نوع_شاريس_بالضبط_واحد_يليمينت_ويث` | `business_rules.operators.SelectMultipleType.shares_exactly_one_element_with` |
| `بوسينيس_روليس_وبيراتورس_سيليكت_مولتيبل_نوع_شاريس_عند_ليست_واحد_يليمينت_ويث` | `business_rules.operators.SelectMultipleType.shares_at_least_one_element_with` |
| `بوسينيس_روليس_وبيراتورس_سيليكت_مولتيبل_نوع_شاريس_نو_يليمينتس_ويث` | `business_rules.operators.SelectMultipleType.shares_no_elements_with` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-business_rules/issues) ومعاه الكود ورسالة الخطأ.
