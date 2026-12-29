Last updated: 2026-12-08

# مكتبة pydifact

مكتبة pydifact للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pydifact`.

حزمة Python: [`pydifact`](https://pypi.org/project/pydifact/). الرخصة: PSF-2.0. الريبو: [apl-pydifact](https://github.com/AmmarBasha2011/apl-pydifact).

## التثبيت

```
عمار مكتبة تحميل pydifact
```

## الاستخدام

```apl
استورد pydifact
```

## الكلمات اللي بتضيفها

**166 عنصراً عربياً** (الدوال: 144، الثوابت: 22).

| الكلمة | بتقابل |
|---|---|
| `بيديفاكت_بارسير_بارسير` | `pydifact.parser.Parser` |
| `بيديفاكت_بارسير_بارسير_بارس` | `pydifact.parser.Parser.parse` |
| `بيديفاكت_بارسير_بارسير_جلب_كونترول_تشاراكتيرس` | `pydifact.parser.Parser.get_control_characters` |
| `بيديفاكت_بارسير_بارسير_كونفيرت_توكينس_إلى_راو_سيجمينتس` | `pydifact.parser.Parser.convert_tokens_to_raw_segments` |
| `بيديفاكت_بارسير_بارسير_كونفيرت_راو_سيجمينت_إلى_سيجمينت` | `pydifact.parser.Parser.convert_raw_segment_to_segment` |
| `بيديفاكت_بارسير_توكين_مكرر` | `pydifact.parser.TokenIterator` |
| `بيديفاكت_بارسير_توكين_مكرر_بوش_باك` | `pydifact.parser.TokenIterator.push_back` |
| `بيديفاكت_توكين_توكين` | `pydifact.token.Token` |
| `بيديفاكت_توكينيزير_توكينيزير` | `pydifact.tokenizer.Tokenizer` |
| `بيديفاكت_توكينيزير_توكينيزير_اقرأ_التالي_حرف` | `pydifact.tokenizer.Tokenizer.read_next_char` |
| `بيديفاكت_توكينيزير_توكينيزير_جلب_التالي_توكين` | `pydifact.tokenizer.Tokenizer.get_next_token` |
| `بيديفاكت_توكينيزير_توكينيزير_جلب_التالي_حرف` | `pydifact.tokenizer.Tokenizer.get_next_char` |
| `بيديفاكت_توكينيزير_توكينيزير_جلب_توكينس` | `pydifact.tokenizer.Tokenizer.get_tokens` |
| `بيديفاكت_توكينيزير_توكينيزير_ستور_كورينت_حرف_اند_اقرأ_التالي` | `pydifact.tokenizer.Tokenizer.store_current_char_and_read_next` |
| `بيديفاكت_توكينيزير_توكينيزير_نهاية_من_ميساج` | `pydifact.tokenizer.Tokenizer.end_of_message` |
| `بيديفاكت_توكينيزير_توكينيزير_هل_كونترول_تشاراكتير` | `pydifact.tokenizer.Tokenizer.is_control_character` |
| `بيديفاكت_توكينيزير_توكينيزير_يكستراكت_ستوريد_تشارس` | `pydifact.tokenizer.Tokenizer.extract_stored_chars` |
| `بيديفاكت_سيجمينتس_سيجمينت` | `pydifact.segments.Segment` |
| `بيديفاكت_سيجمينتس_سيجمينت_فاكتوري` | `pydifact.segments.SegmentFactory` |
| `بيديفاكت_سيجمينتس_سيجمينت_فاكتوري_إنشاء_سيجمينت` | `pydifact.segments.SegmentFactory.create_segment` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-pydifact/issues) ومعاه الكود ورسالة الخطأ.
