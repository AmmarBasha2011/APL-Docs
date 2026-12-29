Last updated: 2026-12-08

# مكتبة la_panic

مكتبة la_panic للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `la_panic`.

حزمة Python: [`la-panic`](https://pypi.org/project/la-panic/). الرخصة: PSF-2.0. الريبو: [apl-la_panic](https://github.com/AmmarBasha2011/apl-la_panic).

## التثبيت

```
عمار مكتبة تحميل la_panic
```

## الاستخدام

```apl
استورد la_panic
```

## الكلمات اللي بتضيفها

**76 عنصراً عربياً** (الدوال: 76، الثوابت: 0).

| الكلمة | بتقابل |
|---|---|
| `لا_بانيك_بانيك_بارسير_ادريسيس_ادريس_سيمبول_مابير_ادريس_سيمبول_مابير` | `la_panic.panic_parser.addresses.address_symbol_mapper.AddressSymbolMapper` |
| `لا_بانيك_بانيك_بارسير_ادريسيس_ادريس_سيمبول_مابير_ادريس_سيمبول_مابير_ادريس_اسم` | `la_panic.panic_parser.addresses.address_symbol_mapper.AddressSymbolMapper.address_name` |
| `لا_بانيك_بانيك_بارسير_ادريسيس_ادريس_سيمبول_مابير_ادريس_سيمبول_مابير_بارس` | `la_panic.panic_parser.addresses.address_symbol_mapper.AddressSymbolMapper.parse` |
| `لا_بانيك_بانيك_بارسير_ادريسيس_ادريس_فورماتير_ريفورمات_ريجيستير_قيمة_إلى_فيت` | `la_panic.panic_parser.addresses.address_formater.reformat_register_value_to_fit` |
| `لا_بانيك_بانيك_بارسير_ادريسيس_لا_ادريس_لا_ادريس` | `la_panic.panic_parser.addresses.la_address.LaAddress` |
| `لا_بانيك_بانيك_بارسير_ادريسيس_لا_ادريس_وسير_ديفينيد_ادريس_ماناجير` | `la_panic.panic_parser.addresses.la_address.UserDefinedAddressManager` |
| `لا_بانيك_بانيك_بارسير_استثناء_لا_بانيك_استثناء` | `la_panic.panic_parser.exception.LaPanicException` |
| `لا_بانيك_بانيك_بارسير_باكتراك_استدعاء_ستاك_ليفيل` | `la_panic.panic_parser.backtrace.CallStackLevel` |
| `لا_بانيك_بانيك_بارسير_باكتراك_باكتراك` | `la_panic.panic_parser.backtrace.Backtrace` |
| `لا_بانيك_بانيك_بارسير_باكتراك_باكتراك_جسون` | `la_panic.panic_parser.backtrace.Backtrace.json` |
| `لا_بانيك_بانيك_بارسير_بانيك_بارسير_بارس_بانيك` | `la_panic.panic_parser.panic_parser.parse_panic` |
| `لا_بانيك_بانيك_بارسير_بانيك_سبيسيفيك_كيرنيل_سبيسيفيك_أساس_كيرنيل_سبيسيفيك_أساس` | `la_panic.panic_parser.panic_specific.kernel_specific_base.KernelSpecificBase` |
| `لا_بانيك_بانيك_بارسير_بانيك_سبيسيفيك_كيرنيل_سبيسيفيك_أساس_كيرنيل_سبيسيفيك_أساس_بارس_كوريس_حالة` | `la_panic.panic_parser.panic_specific.kernel_specific_base.KernelSpecificBase.parse_cores_state` |
| `لا_بانيك_بانيك_بارسير_بانيك_سبيسيفيك_كيرنيل_سبيسيفيك_أساس_كيرنيل_سبيسيفيك_أساس_كور_ريتيريد_ينستروكتيون` | `la_panic.panic_parser.panic_specific.kernel_specific_base.KernelSpecificBase.core_retired_instruction` |
| `لا_بانيك_بانيك_بارسير_بانيك_سبيسيفيك_كيرنيل_سبيسيفيك_أساس_كيرنيل_سبيسيفيك_بانيك` | `la_panic.panic_parser.panic_specific.kernel_specific_base.KernelSpecificPanic` |
| `لا_بانيك_بانيك_بارسير_بانيك_سبيسيفيك_كيرنيل_سبيسيفيك_أساس_كيرنيل_سبيسيفيك_بانيك_بارس_اديتيونال_معلومات` | `la_panic.panic_parser.panic_specific.kernel_specific_base.KernelSpecificPanic.parse_additional_info` |
| `لا_بانيك_بانيك_بارسير_بانيك_سبيسيفيك_كيرنيل_فورك_ريسيت_بانيك_كيرنيل_فورك_ريسيت_اديتيونال_معلومات` | `la_panic.panic_parser.panic_specific.kernel_force_reset_panic.KernelForceResetAdditionalInfo` |
| `لا_بانيك_بانيك_بارسير_بانيك_سبيسيفيك_كيرنيل_فورك_ريسيت_بانيك_كيرنيل_فورك_ريسيت_اديتيونال_معلومات_بارس_اديتيونال_معلومات` | `la_panic.panic_parser.panic_specific.kernel_force_reset_panic.KernelForceResetAdditionalInfo.parse_additional_info` |
| `لا_بانيك_بانيك_بارسير_بانيك_سبيسيفيك_كيرنيل_فورك_ريسيت_بانيك_كيرنيل_فورك_ريسيت_اديتيونال_معلومات_كيكستس_ين_باكتراك` | `la_panic.panic_parser.panic_specific.kernel_force_reset_panic.KernelForceResetAdditionalInfo.kexts_in_backtrace` |
| `لا_بانيك_بانيك_بارسير_بانيك_سبيسيفيك_كيرنيل_فول_بانيك_كيرنيل_فول_بانيك_اديتيونال_معلومات` | `la_panic.panic_parser.panic_specific.kernel_full_panic.KernelFullPanicAdditionalInfo` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-la_panic/issues) ومعاه الكود ورسالة الخطأ.
