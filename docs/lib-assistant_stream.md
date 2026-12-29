Last updated: 2026-12-08

# مكتبة assistant_stream

مكتبة assistant_stream للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `assistant_stream`.

حزمة Python: [`assistant-stream`](https://pypi.org/project/assistant-stream/). الرخصة: PSF-2.0. الريبو: [apl-assistant_stream](https://github.com/AmmarBasha2011/apl-assistant_stream).

## التثبيت

```
عمار مكتبة تحميل assistant_stream
```

## الاستخدام

```apl
استورد assistant_stream
```

## الكلمات اللي بتضيفها

**162 عنصراً عربياً** (الدوال: 136، الثوابت: 26).

| الكلمة | بتقابل |
|---|---|
| `اسيستانت_تدفق_اسيستانت_تدفق_مقطع_انوتاتيونس_مقطع` | `assistant_stream.assistant_stream_chunk.AnnotationsChunk` |
| `اسيستانت_تدفق_اسيستانت_تدفق_مقطع_بيانات_مقطع` | `assistant_stream.assistant_stream_chunk.DataChunk` |
| `اسيستانت_تدفق_اسيستانت_تدفق_مقطع_تول_استدعاء_ارجس_نص_فينيش_مقطع` | `assistant_stream.assistant_stream_chunk.ToolCallArgsTextFinishChunk` |
| `اسيستانت_تدفق_اسيستانت_تدفق_مقطع_تول_استدعاء_بداية_مقطع` | `assistant_stream.assistant_stream_chunk.ToolCallBeginChunk` |
| `اسيستانت_تدفق_اسيستانت_تدفق_مقطع_تول_استدعاء_فرق_مقطع` | `assistant_stream.assistant_stream_chunk.ToolCallDeltaChunk` |
| `اسيستانت_تدفق_اسيستانت_تدفق_مقطع_تول_نتيجة_مقطع` | `assistant_stream.assistant_stream_chunk.ToolResultChunk` |
| `اسيستانت_تدفق_اسيستانت_تدفق_مقطع_حدّث_حالة_مقطع` | `assistant_stream.assistant_stream_chunk.UpdateStateChunk` |
| `اسيستانت_تدفق_اسيستانت_تدفق_مقطع_خطأ_مقطع` | `assistant_stream.assistant_stream_chunk.ErrorChunk` |
| `اسيستانت_تدفق_اسيستانت_تدفق_مقطع_ريسونينج_جزء_بدء_مقطع` | `assistant_stream.assistant_stream_chunk.ReasoningPartStartChunk` |
| `اسيستانت_تدفق_اسيستانت_تدفق_مقطع_ريسونينج_فرق_مقطع` | `assistant_stream.assistant_stream_chunk.ReasoningDeltaChunk` |
| `اسيستانت_تدفق_اسيستانت_تدفق_مقطع_ساورك_مقطع` | `assistant_stream.assistant_stream_chunk.SourceChunk` |
| `اسيستانت_تدفق_اسيستانت_تدفق_مقطع_ستيب_بدء_مقطع` | `assistant_stream.assistant_stream_chunk.StepStartChunk` |
| `اسيستانت_تدفق_اسيستانت_تدفق_مقطع_ستيب_فينيش_مقطع` | `assistant_stream.assistant_stream_chunk.StepFinishChunk` |
| `اسيستانت_تدفق_اسيستانت_تدفق_مقطع_ملف_مقطع` | `assistant_stream.assistant_stream_chunk.FileChunk` |
| `اسيستانت_تدفق_اسيستانت_تدفق_مقطع_نص_فرق_مقطع` | `assistant_stream.assistant_stream_chunk.TextDeltaChunk` |
| `اسيستانت_تدفق_اسيستانت_تدفق_مقطع_وبجيكت_تدفق_ألحق_نص_وبيراتيون` | `assistant_stream.assistant_stream_chunk.ObjectStreamAppendTextOperation` |
| `اسيستانت_تدفق_اسيستانت_تدفق_مقطع_وبجيكت_تدفق_ضبط_وبيراتيون` | `assistant_stream.assistant_stream_chunk.ObjectStreamSetOperation` |
| `اسيستانت_تدفق_حالة_اسيستانت_حالة` | `assistant_stream.state.AssistantState` |
| `اسيستانت_تدفق_حالة_اسيستانت_حالة_ابلي` | `assistant_stream.state.AssistantState.apply` |
| `اسيستانت_تدفق_حالة_اسيستانت_حالة_درافت` | `assistant_stream.state.AssistantState.draft` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-assistant_stream/issues) ومعاه الكود ورسالة الخطأ.
