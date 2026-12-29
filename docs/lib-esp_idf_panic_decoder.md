Last updated: 2026-12-08

# مكتبة esp_idf_panic_decoder

مكتبة esp_idf_panic_decoder للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `esp_idf_panic_decoder`.

حزمة Python: [`esp_idf_panic_decoder`](https://pypi.org/project/esp_idf_panic_decoder/). الرخصة: PSF-2.0. الريبو: [apl-esp_idf_panic_decoder](https://github.com/AmmarBasha2011/apl-esp_idf_panic_decoder).

## التثبيت

```
عمار مكتبة تحميل esp_idf_panic_decoder
```

## الاستخدام

```apl
استورد esp_idf_panic_decoder
```

## الكلمات اللي بتضيفها

**20 عنصراً عربياً** (الدوال: 18، الثوابت: 2).

| الكلمة | بتقابل |
|---|---|
| `يسب_يدف_بانيك_ديكودير_اوتبوت_هيلبيرس_ريد_برينت` | `esp_idf_panic_decoder.output_helpers.red_print` |
| `يسب_يدف_بانيك_ديكودير_بانيك_اوتبوت_ديكودير_بانيك_اوتبوت_ديكودير` | `esp_idf_panic_decoder.panic_output_decoder.PanicOutputDecoder` |
| `يسب_يدف_بانيك_ديكودير_بانيك_اوتبوت_ديكودير_بانيك_اوتبوت_ديكودير_بروسيس_بانيك_اوتبوت` | `esp_idf_panic_decoder.panic_output_decoder.PanicOutputDecoder.process_panic_output` |
| `يسب_يدف_بانيك_ديكودير_بك_ادريس_ديكودير_بك_ادريس_ديكودير` | `esp_idf_panic_decoder.pc_address_decoder.PcAddressDecoder` |
| `يسب_يدف_بانيك_ديكودير_بك_ادريس_ديكودير_بك_ادريس_ديكودير_بارس_ادر_2_سطر_اوتبوت` | `esp_idf_panic_decoder.pc_address_decoder.PcAddressDecoder.parse_addr2line_output` |
| `يسب_يدف_بانيك_ديكودير_بك_ادريس_ديكودير_بك_ادريس_ديكودير_بيرفورم_ادر_2_سطر` | `esp_idf_panic_decoder.pc_address_decoder.PcAddressDecoder.perform_addr2line` |
| `يسب_يدف_بانيك_ديكودير_بك_ادريس_ديكودير_بك_ادريس_ديكودير_ترانسلات_ادريسيس` | `esp_idf_panic_decoder.pc_address_decoder.PcAddressDecoder.translate_addresses` |
| `يسب_يدف_بانيك_ديكودير_بك_ادريس_ديكودير_بك_ادريس_ديكودير_ديكود_ادريس` | `esp_idf_panic_decoder.pc_address_decoder.PcAddressDecoder.decode_address` |
| `يسب_يدف_بانيك_ديكودير_بك_ادريس_ديكودير_بك_ادريس_لوكاتيون` | `esp_idf_panic_decoder.pc_address_decoder.PcAddressLocation` |
| `يسب_يدف_بانيك_ديكودير_بك_ادريس_ماتشير_بك_ادريس_ماتشير` | `esp_idf_panic_decoder.pc_address_matcher.PcAddressMatcher` |
| `يسب_يدف_بانيك_ديكودير_بك_ادريس_ماتشير_بك_ادريس_ماتشير_هل_يكسيكوتابل_ادريس` | `esp_idf_panic_decoder.pc_address_matcher.PcAddressMatcher.is_executable_address` |
| `يسب_يدف_بانيك_ديكودير_جدب_بانيك_سيرفير_بارس_يدف_ريسكف_بانيك_اوتبوت` | `esp_idf_panic_decoder.gdb_panic_server.parse_idf_riscv_panic_output` |
| `يسب_يدف_بانيك_ديكودير_جدب_بانيك_سيرفير_بانيك_معلومات` | `esp_idf_panic_decoder.gdb_panic_server.PanicInfo` |
| `يسب_يدف_بانيك_ديكودير_جدب_بانيك_سيرفير_بويلد_ريسكف_بانيك_اوتبوت_بارسير` | `esp_idf_panic_decoder.gdb_panic_server.build_riscv_panic_output_parser` |
| `يسب_يدف_بانيك_ديكودير_جدب_بانيك_سيرفير_جدب_سيرفير` | `esp_idf_panic_decoder.gdb_panic_server.GdbServer` |
| `يسب_يدف_بانيك_ديكودير_جدب_بانيك_سيرفير_جدب_سيرفير_شغّل` | `esp_idf_panic_decoder.gdb_panic_server.GdbServer.run` |
| `يسب_يدف_بانيك_ديكودير_جدب_بانيك_سيرفير_جلب_ستاك_ادر_اند_بيانات` | `esp_idf_panic_decoder.gdb_panic_server.get_stack_addr_and_data` |
| `يسب_يدف_بانيك_ديكودير_جدب_بانيك_سيرفير_مين` | `esp_idf_panic_decoder.gdb_panic_server.main` |
| `يسب_يدف_بانيك_ديكودير_اوتبوت_هيلبيرس_ANSI_RED` | `esp_idf_panic_decoder.output_helpers.ANSI_RED` |
| `يسب_يدف_بانيك_ديكودير_اوتبوت_هيلبيرس_ANSI_نورمال` | `esp_idf_panic_decoder.output_helpers.ANSI_NORMAL` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-esp_idf_panic_decoder/issues) ومعاه الكود ورسالة الخطأ.
