Last updated: 2026-12-08

# مكتبة nptdms

مكتبة nptdms للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `nptdms`.

حزمة Python: [`npTDMS`](https://pypi.org/project/npTDMS/). الرخصة: PSF-2.0. الريبو: [apl-nptdms](https://github.com/AmmarBasha2011/apl-nptdms).

## التثبيت

```
عمار مكتبة تحميل nptdms
```

## الاستخدام

```apl
استورد nptdms
```

## الكلمات اللي بتضيفها

**229 عنصراً عربياً** (الدوال: 213، الثوابت: 16).

| الكلمة | بتقابل |
|---|---|
| `نبتدمس_أساس_سيجمينت_أساس_بيانات_ريدير` | `nptdms.base_segment.BaseDataReader` |
| `نبتدمس_أساس_سيجمينت_أساس_بيانات_ريدير_اقرأ_بيانات_تشونكس` | `nptdms.base_segment.BaseDataReader.read_data_chunks` |
| `نبتدمس_أساس_سيجمينت_أساس_بيانات_ريدير_اقرأ_تشانيل_بيانات_تشونكس` | `nptdms.base_segment.BaseDataReader.read_channel_data_chunks` |
| `نبتدمس_أساس_سيجمينت_أساس_سيجمينت_وبجيكت` | `nptdms.base_segment.BaseSegmentObject` |
| `نبتدمس_أساس_سيجمينت_أساس_سيجمينت_وبجيكت_اقرأ_راو_بيانات_فهرس` | `nptdms.base_segment.BaseSegmentObject.read_raw_data_index` |
| `نبتدمس_أساس_سيجمينت_اقرأ_ينتيرليفيد_سيجمينت_بايتات` | `nptdms.base_segment.read_interleaved_segment_bytes` |
| `نبتدمس_أساس_سيجمينت_بيانات_مقطع_إلى_تشانيل_مقطع` | `nptdms.base_segment.data_chunk_to_channel_chunk` |
| `نبتدمس_أساس_سيجمينت_راو_بيانات_مقطع` | `nptdms.base_segment.RawDataChunk` |
| `نبتدمس_أساس_سيجمينت_راو_بيانات_مقطع_تشانيل_بيانات` | `nptdms.base_segment.RawDataChunk.channel_data` |
| `نبتدمس_أساس_سيجمينت_راو_بيانات_مقطع_سكالير_بيانات` | `nptdms.base_segment.RawDataChunk.scaler_data` |
| `نبتدمس_أساس_سيجمينت_راو_بيانات_مقطع_يمبتي` | `nptdms.base_segment.RawDataChunk.empty` |
| `نبتدمس_أساس_سيجمينت_راو_تشانيل_بيانات_مقطع` | `nptdms.base_segment.RawChannelDataChunk` |
| `نبتدمس_أساس_سيجمينت_راو_تشانيل_بيانات_مقطع_تشانيل_بيانات` | `nptdms.base_segment.RawChannelDataChunk.channel_data` |
| `نبتدمس_أساس_سيجمينت_راو_تشانيل_بيانات_مقطع_سكالير_بيانات` | `nptdms.base_segment.RawChannelDataChunk.scaler_data` |
| `نبتدمس_أساس_سيجمينت_راو_تشانيل_بيانات_مقطع_يمبتي` | `nptdms.base_segment.RawChannelDataChunk.empty` |
| `نبتدمس_أساس_سيجمينت_فرومفيل` | `nptdms.base_segment.fromfile` |
| `نبتدمس_أنواع_بايتات` | `nptdms.types.Bytes` |
| `نبتدمس_أنواع_بولين` | `nptdms.types.Boolean` |
| `نبتدمس_أنواع_بولين_اقرأ` | `nptdms.types.Boolean.read` |
| `نبتدمس_أنواع_تدس_بيانات_نوع` | `nptdms.types.tds_data_type` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-nptdms/issues) ومعاه الكود ورسالة الخطأ.
