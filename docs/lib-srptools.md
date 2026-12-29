Last updated: 2026-12-08

# مكتبة srptools

مكتبة srptools للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `srptools`.

حزمة Python: [`srptools`](https://pypi.org/project/srptools/). الرخصة: PSF-2.0. الريبو: [apl-srptools](https://github.com/AmmarBasha2011/apl-srptools).

## التثبيت

```
عمار مكتبة تحميل srptools
```

## الاستخدام

```apl
استورد srptools
```

## الكلمات اللي بتضيفها

**75 عنصراً عربياً** (الدوال: 44، الثوابت: 31).

| الكلمة | بتقابل |
|---|---|
| `سربتولس_سيرفير_SRP_سيرفير_سيسيون` | `srptools.server.SRPServerSession` |
| `سربتولس_سيرفير_SRP_سيرفير_سيسيون_فيريفي_بروف` | `srptools.server.SRPServerSession.verify_proof` |
| `سربتولس_سيرفير_SRP_سيرفير_سيسيون_ينيت_سيسيون_مفتاح` | `srptools.server.SRPServerSession.init_session_key` |
| `سربتولس_كلي_أضف_بريسيت_خيار` | `srptools.cli.add_preset_option` |
| `سربتولس_كلي_اقرأ_سيكريت` | `srptools.cli.read_secret` |
| `سربتولس_كلي_كومون_خيارات` | `srptools.cli.common_options` |
| `سربتولس_كلي_مين` | `srptools.cli.main` |
| `سربتولس_كلينت_SRP_كلينت_سيسيون` | `srptools.client.SRPClientSession` |
| `سربتولس_كلينت_SRP_كلينت_سيسيون_فيريفي_بروف` | `srptools.client.SRPClientSession.verify_proof` |
| `سربتولس_كلينت_SRP_كلينت_سيسيون_ينيت_أساس` | `srptools.client.SRPClientSession.init_base` |
| `سربتولس_كلينت_SRP_كلينت_سيسيون_ينيت_سيسيون_مفتاح` | `srptools.client.SRPClientSession.init_session_key` |
| `سربتولس_كومون_SRP_سيسيون_أساس` | `srptools.common.SRPSessionBase` |
| `سربتولس_كومون_SRP_سيسيون_أساس_بروسيس` | `srptools.common.SRPSessionBase.process` |
| `سربتولس_كومون_SRP_سيسيون_أساس_فيريفي_بروف` | `srptools.common.SRPSessionBase.verify_proof` |
| `سربتولس_كومون_SRP_سيسيون_أساس_ينيت_أساس` | `srptools.common.SRPSessionBase.init_base` |
| `سربتولس_كومون_SRP_سيسيون_أساس_ينيت_سيسيون_مفتاح` | `srptools.common.SRPSessionBase.init_session_key` |
| `سربتولس_كومون_SRP_سيسيون_أساس_ينيت_سيسيون_مفتاح_بروف` | `srptools.common.SRPSessionBase.init_session_key_proof` |
| `سربتولس_كومون_SRP_سيسيون_أساس_ينيت_كومون_سيكريت` | `srptools.common.SRPSessionBase.init_common_secret` |
| `سربتولس_كونتيكست_SRP_كونتيكست` | `srptools.context.SRPContext` |
| `سربتولس_كونتيكست_SRP_كونتيكست_جلب_سيرفير_بريماستير_سيكريت` | `srptools.context.SRPContext.get_server_premaster_secret` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-srptools/issues) ومعاه الكود ورسالة الخطأ.
