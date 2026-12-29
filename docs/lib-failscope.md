Last updated: 2026-12-09

# مكتبة failscope

مكتبة failscope للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `failscope`.

حزمة Python: [`failscope`](https://pypi.org/project/failscope/). الرخصة: PSF-2.0. الريبو: [apl-failscope](https://github.com/AmmarBasha2011/apl-failscope).

## التثبيت

```
عمار مكتبة تحميل failscope
```

## الاستخدام

```apl
استورد failscope
```

## الكلمات اللي بتضيفها

**65 عنصراً عربياً** (الدوال: 38، الثوابت: 27).

| الكلمة | بتقابل |
|---|---|
| `فيلسكوب_بريبروسيسور_بريبروسيس` | `failscope.preprocessor.preprocess` |
| `فيلسكوب_بريبروسيسور_بريبروسيسيد_سجل` | `failscope.preprocessor.PreprocessedLog` |
| `فيلسكوب_بريبروسيسور_جينيرات_فينجيربرينت` | `failscope.preprocessor.generate_fingerprint` |
| `فيلسكوب_بريبروسيسور_خطأ_فينجيربرينت` | `failscope.preprocessor.ErrorFingerprint` |
| `فيلسكوب_بريبروسيسور_ستريب_نويس` | `failscope.preprocessor.strip_noise` |
| `فيلسكوب_بريبروسيسور_سمارت_ترونكات` | `failscope.preprocessor.smart_truncate` |
| `فيلسكوب_بريبروسيسور_يكستراكت_خطأ_سيجنالس` | `failscope.preprocessor.extract_error_signals` |
| `فيلسكوب_بلوجين_بيتيست_ادوبتيون` | `failscope.plugin.pytest_addoption` |
| `فيلسكوب_بلوجين_بيتيست_كونفيجور` | `failscope.plugin.pytest_configure` |
| `فيلسكوب_بلوجين_فيلسكوب_بلوجين` | `failscope.plugin.FailscopePlugin` |
| `فيلسكوب_بلوجين_فيلسكوب_بلوجين_بيتيست_تيرمينال_سوماري` | `failscope.plugin.FailscopePlugin.pytest_terminal_summary` |
| `فيلسكوب_بلوجين_فيلسكوب_بلوجين_بيتيست_رونتيست_ماكيريبورت` | `failscope.plugin.FailscopePlugin.pytest_runtest_makereport` |
| `فيلسكوب_بلوجين_فيلسكوب_بلوجين_بيتيست_سيسيونفينيش` | `failscope.plugin.FailscopePlugin.pytest_sessionfinish` |
| `فيلسكوب_ركا_ينجين_LLM_بروفيدير` | `failscope.rca_engine.LLMProvider` |
| `فيلسكوب_ركا_ينجين_LLM_كلينت` | `failscope.rca_engine.LLMClient` |
| `فيلسكوب_ركا_ينجين_LLM_كلينت_اكومبليت` | `failscope.rca_engine.LLMClient.acomplete` |
| `فيلسكوب_ركا_ينجين_LLM_كلينت_كومبليت` | `failscope.rca_engine.LLMClient.complete` |
| `فيلسكوب_ركا_ينجين_RCA_نتيجة` | `failscope.rca_engine.RCAResult` |
| `فيلسكوب_ركا_ينجين_دوال_اجينت_RCA` | `failscope.rca_engine.DualAgentRCA` |
| `فيلسكوب_ركا_ينجين_دوال_اجينت_RCA_اناليز` | `failscope.rca_engine.DualAgentRCA.analyze` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-failscope/issues) ومعاه الكود ورسالة الخطأ.
