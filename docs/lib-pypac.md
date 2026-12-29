Last updated: 2026-12-08

# مكتبة pypac

مكتبة pypac للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pypac`.

حزمة Python: [`PyPAC`](https://pypi.org/project/PyPAC/). الرخصة: PSF-2.0. الريبو: [apl-pypac](https://github.com/AmmarBasha2011/apl-pypac).

## التثبيت

```
عمار مكتبة تحميل pypac
```

## الاستخدام

```apl
استورد pypac
```

## الكلمات اللي بتضيفها

**60 عنصراً عربياً** (الدوال: 52، الثوابت: 8).

| الكلمة | بتقابل |
|---|---|
| `بيباك_ابي_PAC_سيسيون` | `pypac.api.PACSession` |
| `بيباك_ابي_PAC_سيسيون_جلب_باك` | `pypac.api.PACSession.get_pac` |
| `بيباك_ابي_PAC_سيسيون_دو_بروكسي_فيلوفير` | `pypac.api.PACSession.do_proxy_failover` |
| `بيباك_ابي_PAC_سيسيون_ريكويست` | `pypac.api.PACSession.request` |
| `بيباك_ابي_افتراضي_بروكسي_فيل_استثناء_صفّي` | `pypac.api.default_proxy_fail_exception_filter` |
| `بيباك_ابي_افتراضي_بروكسي_فيل_ريسبونس_صفّي` | `pypac.api.default_proxy_fail_response_filter` |
| `بيباك_ابي_باك_كونتيكست_فور_ورل` | `pypac.api.pac_context_for_url` |
| `بيباك_ابي_جلب_باك` | `pypac.api.get_pac` |
| `بيباك_ابي_دونلود_باك` | `pypac.api.download_pac` |
| `بيباك_ابي_كوليكت_باك_ورلس` | `pypac.api.collect_pac_urls` |
| `بيباك_بارسير_PAC_ملف` | `pypac.parser.PACFile` |
| `بيباك_بارسير_PAC_ملف_جد_بروكسي_فور_ورل` | `pypac.parser.PACFile.find_proxy_for_url` |
| `بيباك_بارسير_بارس_باك_قيمة` | `pypac.parser.parse_pac_value` |
| `بيباك_بارسير_باك_كومبليكسيتي_خطأ` | `pypac.parser.PacComplexityError` |
| `بيباك_بارسير_بروكسي_ورل` | `pypac.parser.proxy_url` |
| `بيباك_بارسير_بيمبورت_خطأ` | `pypac.parser.PyimportError` |
| `بيباك_بارسير_فونكتيونس_اليرت` | `pypac.parser_functions.alert` |
| `بيباك_بارسير_فونكتيونس_تاريخ_مدى` | `pypac.parser_functions.dateRange` |
| `بيباك_بارسير_فونكتيونس_دنس_دومين_ليفيلس` | `pypac.parser_functions.dnsDomainLevels` |
| `بيباك_بارسير_فونكتيونس_دنس_دومين_هل` | `pypac.parser_functions.dnsDomainIs` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-pypac/issues) ومعاه الكود ورسالة الخطأ.
