Last updated: 2026-12-08

# مكتبة multi_model_server

مكتبة mms للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `mms`.

حزمة Python: [`multi-model-server`](https://pypi.org/project/multi-model-server/). الرخصة: PSF-2.0. الريبو: [apl-multi_model_server](https://github.com/AmmarBasha2011/apl-multi_model_server).

## التثبيت

```
عمار مكتبة تحميل multi_model_server
```

## الاستخدام

```apl
استورد mms
```

## الكلمات اللي بتضيفها

**88 عنصراً عربياً** (الدوال: 80، الثوابت: 8).

| الكلمة | بتقابل |
|---|---|
| `مس_ارج_بارسير_ارج_بارسير` | `mms.arg_parser.ArgParser` |
| `مس_ارج_بارسير_ارج_بارسير_مس_بارسير` | `mms.arg_parser.ArgParser.mms_parser` |
| `مس_ارج_بارسير_ارج_بارسير_موديل_سيرفيك_وركير_ارجس` | `mms.arg_parser.ArgParser.model_service_worker_args` |
| `مس_ارج_بارسير_ارج_بارسير_نص_2_منطقي` | `mms.arg_parser.ArgParser.str2bool` |
| `مس_ارج_بارسير_ارج_بارسير_يكستراكت_ارجس` | `mms.arg_parser.ArgParser.extract_args` |
| `مس_بروتوكول_وتف_ميساج_هاندلير_إنشاء_بريديكت_ريسبونس` | `mms.protocol.otf_message_handler.create_predict_response` |
| `مس_بروتوكول_وتف_ميساج_هاندلير_إنشاء_حمّل_موديل_ريسبونس` | `mms.protocol.otf_message_handler.create_load_model_response` |
| `مس_بروتوكول_وتف_ميساج_هاندلير_ريتريف_مسج` | `mms.protocol.otf_message_handler.retrieve_msg` |
| `مس_بروتوكول_وتف_ميساج_هاندلير_ينكود_ريسبونس_هيديرس` | `mms.protocol.otf_message_handler.encode_response_headers` |
| `مس_سيرفيك_بريديكتيون_استثناء` | `mms.service.PredictionException` |
| `مس_سيرفيك_سيرفيك` | `mms.service.Service` |
| `مس_سيرفيك_سيرفيك_بريديكت` | `mms.service.Service.predict` |
| `مس_سيرفيك_سيرفيك_ريتريف_بيانات_فور_ينفيرينك` | `mms.service.Service.retrieve_data_for_inference` |
| `مس_سيرفيك_يميت_ميتريكس` | `mms.service.emit_metrics` |
| `مس_كونتيكست_ريكويست_بروسيسور` | `mms.context.RequestProcessor` |
| `مس_كونتيكست_ريكويست_بروسيسور_أضف_ريسبونس_بروبيرتي` | `mms.context.RequestProcessor.add_response_property` |
| `مس_كونتيكست_ريكويست_بروسيسور_جلب_ريسبونس_ستاتوس_فراس` | `mms.context.RequestProcessor.get_response_status_phrase` |
| `مس_كونتيكست_ريكويست_بروسيسور_جلب_ريسبونس_ستاتوس_كود` | `mms.context.RequestProcessor.get_response_status_code` |
| `مس_كونتيكست_ريكويست_بروسيسور_جلب_ريسبونس_هيدير` | `mms.context.RequestProcessor.get_response_header` |
| `مس_كونتيكست_ريكويست_بروسيسور_جلب_ريسبونس_هيديرس` | `mms.context.RequestProcessor.get_response_headers` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-multi_model_server/issues) ومعاه الكود ورسالة الخطأ.
