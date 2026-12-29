Last updated: 2026-12-08

# مكتبة dag_factory

مكتبة dagfactory للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `dagfactory`.

حزمة Python: [`dag-factory`](https://pypi.org/project/dag-factory/). الرخصة: PSF-2.0. الريبو: [apl-dag_factory](https://github.com/AmmarBasha2011/apl-dag_factory).

## التثبيت

```
عمار مكتبة تحميل dag_factory
```

## الاستخدام

```apl
استورد dagfactory
```

## الكلمات اللي بتضيفها

**66 عنصراً عربياً** (الدوال: 56، الثوابت: 10).

| الكلمة | بتقابل |
|---|---|
| `داجفاكتوري_بارسيرس_ساف_يفال_فيسيتور` | `dagfactory.parsers.SafeEvalVisitor` |
| `داجفاكتوري_بارسيرس_ساف_يفال_فيسيتور_جينيريك_فيسيت` | `dagfactory.parsers.SafeEvalVisitor.generic_visit` |
| `داجفاكتوري_بارسيرس_ساف_يفال_فيسيتور_فيسيت_اسم` | `dagfactory.parsers.SafeEvalVisitor.visit_Name` |
| `داجفاكتوري_بارسيرس_ساف_يفال_فيسيتور_فيسيت_بين_وب` | `dagfactory.parsers.SafeEvalVisitor.visit_BinOp` |
| `داجفاكتوري_بارسيرس_ساف_يفال_فيسيتور_فيسيت_كونستانت` | `dagfactory.parsers.SafeEvalVisitor.visit_Constant` |
| `داجفاكتوري_بارسيرس_ساف_يفال_فيسيتور_فيسيت_يكسبريسيون` | `dagfactory.parsers.SafeEvalVisitor.visit_Expression` |
| `داجفاكتوري_بارسيرس_ساف_يفال_فيسيتور_يفالوات` | `dagfactory.parsers.SafeEvalVisitor.evaluate` |
| `داجفاكتوري_بلوجين_داج_فاكتوري_بلوجين` | `dagfactory.plugin.DagFactoryPlugin` |
| `داجفاكتوري_تيليميتري_شاولد_يميت` | `dagfactory.telemetry.should_emit` |
| `داجفاكتوري_تيليميتري_كوليكت_ستاندارد_وساج_ميتريكس` | `dagfactory.telemetry.collect_standard_usage_metrics` |
| `داجفاكتوري_تيليميتري_يميت_وساج_ميتريكس` | `dagfactory.telemetry.emit_usage_metrics` |
| `داجفاكتوري_تيليميتري_يميت_وساج_ميتريكس_يف_ينابليد` | `dagfactory.telemetry.emit_usage_metrics_if_enabled` |
| `داجفاكتوري_داجبويلدير_داج_بويلدير` | `dagfactory.dagbuilder.DagBuilder` |
| `داجفاكتوري_داجبويلدير_داج_بويلدير_ادجوست_جينيرال_تاسك_بارامس` | `dagfactory.dagbuilder.DagBuilder.adjust_general_task_params` |
| `داجفاكتوري_داجبويلدير_داج_بويلدير_بروسيس_ملف_ويث_داتاسيتس` | `dagfactory.dagbuilder.DagBuilder.process_file_with_datasets` |
| `داجفاكتوري_داجبويلدير_داج_بويلدير_بويلد` | `dagfactory.dagbuilder.DagBuilder.build` |
| `داجفاكتوري_داجبويلدير_داج_بويلدير_توبولوجيكال_رتّب_تاسكس` | `dagfactory.dagbuilder.DagBuilder.topological_sort_tasks` |
| `داجفاكتوري_داجبويلدير_داج_بويلدير_جلب_داج_بارامس` | `dagfactory.dagbuilder.DagBuilder.get_dag_params` |
| `داجفاكتوري_داجبويلدير_داج_بويلدير_ريبلاك_كوارجس_قيم_اس_تاسكس` | `dagfactory.dagbuilder.DagBuilder.replace_kwargs_values_as_tasks` |
| `داجفاكتوري_داجبويلدير_داج_بويلدير_ريبلاك_يكسباند_قيم` | `dagfactory.dagbuilder.DagBuilder.replace_expand_values` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-dag_factory/issues) ومعاه الكود ورسالة الخطأ.
