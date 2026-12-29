Last updated: 2026-12-08

# مكتبة beautysh

مكتبة beautysh للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `beautysh`.

حزمة Python: [`beautysh`](https://pypi.org/project/beautysh/). الرخصة: PSF-2.0. الريبو: [apl-beautysh](https://github.com/AmmarBasha2011/apl-beautysh).

## التثبيت

```
عمار مكتبة تحميل beautysh
```

## الاستخدام

```apl
استورد beautysh
```

## الكلمات اللي بتضيفها

**58 عنصراً عربياً** (الدوال: 44، الثوابت: 14).

| الكلمة | بتقابل |
|---|---|
| `بيوتيش_أنواع_بيوتيش_إعداد` | `beautysh.types.BeautyshConfig` |
| `بيوتيش_أنواع_فورماتير_حالة` | `beautysh.types.FormatterState` |
| `بيوتيش_إعداد_ابلي_إعداد_إلى_ينستانك` | `beautysh.config.apply_config_to_instance` |
| `بيوتيش_إعداد_حمّل_إعداد_فروم_بيبروجيكت` | `beautysh.config.load_config_from_pyproject` |
| `بيوتيش_إعداد_حمّل_إعداد_فروم_يديتوركونفيج` | `beautysh.config.load_config_from_editorconfig` |
| `بيوتيش_إعداد_ميرج_كونفيجس` | `beautysh.config.merge_configs` |
| `بيوتيش_بارسير_باش_بارسير` | `beautysh.parser.BashParser` |
| `بيوتيش_بارسير_باش_بارسير_جلب_تيست_ريكورد` | `beautysh.parser.BashParser.get_test_record` |
| `بيوتيش_بارسير_باش_بارسير_ديتيكت_فونكتيون_ستيل` | `beautysh.parser.BashParser.detect_function_style` |
| `بيوتيش_بارسير_باش_بارسير_ديتيكت_هيريدوك` | `beautysh.parser.BashParser.detect_heredoc` |
| `بيوتيش_بارسير_باش_بارسير_ديتيكت_ونكلوسيد_كوت` | `beautysh.parser.BashParser.detect_unclosed_quote` |
| `بيوتيش_بارسير_باش_بارسير_نورماليز_دو_كاس_أسطر` | `beautysh.parser.BashParser.normalize_do_case_lines` |
| `بيوتيش_بارسير_باش_بارسير_هل_سطر_كونتينواتيون` | `beautysh.parser.BashParser.is_line_continuation` |
| `بيوتيش_بارسير_باش_بارسير_هل_هيريدوك_كوتيد` | `beautysh.parser.BashParser.is_heredoc_quoted` |
| `بيوتيش_ترانسفورميرس_ستيل_ترانسفورمير` | `beautysh.transformers.StyleTransformer` |
| `بيوتيش_ترانسفورميرس_ستيل_ترانسفورمير_ابلي_فاريابل_ستيل` | `beautysh.transformers.StyleTransformer.apply_variable_style` |
| `بيوتيش_ترانسفورميرس_ستيل_ترانسفورمير_تشانج_فونكتيون_ستيل` | `beautysh.transformers.StyleTransformer.change_function_style` |
| `بيوتيش_ترانسفورميرس_ستيل_ترانسفورمير_ينسور_سباك_قبل_داوبل_سيميكولون` | `beautysh.transformers.StyleTransformer.ensure_space_before_double_semicolon` |
| `بيوتيش_ترانسفورميرس_فونكتيون_ستيل_بارسير` | `beautysh.transformers.FunctionStyleParser` |
| `بيوتيش_ترانسفورميرس_فونكتيون_ستيل_بارسير_بارس_فونكتيون_ستيل` | `beautysh.transformers.FunctionStyleParser.parse_function_style` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-beautysh/issues) ومعاه الكود ورسالة الخطأ.
