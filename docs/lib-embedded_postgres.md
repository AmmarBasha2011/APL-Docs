Last updated: 2026-12-08

# مكتبة embedded_postgres

مكتبة embedded_postgres للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `embedded_postgres`.

حزمة Python: [`embedded-postgres`](https://pypi.org/project/embedded-postgres/). الرخصة: PSF-2.0. الريبو: [apl-embedded_postgres](https://github.com/AmmarBasha2011/apl-embedded_postgres).

## التثبيت

```
عمار مكتبة تحميل embedded_postgres
```

## الاستخدام

```apl
استورد embedded_postgres
```

## الكلمات اللي بتضيفها

**25 عنصراً عربياً** (الدوال: 25، الثوابت: 0).

| الكلمة | بتقابل |
|---|---|
| `يمبيديد_بوستجريس_بوستجريس_سيرفير_بوستجريس_سيرفير` | `embedded_postgres.postgres_server.PostgresServer` |
| `يمبيديد_بوستجريس_بوستجريس_سيرفير_بوستجريس_سيرفير_بسقل` | `embedded_postgres.postgres_server.PostgresServer.psql` |
| `يمبيديد_بوستجريس_بوستجريس_سيرفير_بوستجريس_سيرفير_جلب_بوستماستير_معلومات` | `embedded_postgres.postgres_server.PostgresServer.get_postmaster_info` |
| `يمبيديد_بوستجريس_بوستجريس_سيرفير_بوستجريس_سيرفير_جلب_بيد` | `embedded_postgres.postgres_server.PostgresServer.get_pid` |
| `يمبيديد_بوستجريس_بوستجريس_سيرفير_بوستجريس_سيرفير_جلب_وري` | `embedded_postgres.postgres_server.PostgresServer.get_uri` |
| `يمبيديد_بوستجريس_بوستجريس_سيرفير_بوستجريس_سيرفير_كلينوب` | `embedded_postgres.postgres_server.PostgresServer.cleanup` |
| `يمبيديد_بوستجريس_بوستجريس_سيرفير_بوستجريس_سيرفير_ينسور_بجداتا_ينيتيد` | `embedded_postgres.postgres_server.PostgresServer.ensure_pgdata_inited` |
| `يمبيديد_بوستجريس_بوستجريس_سيرفير_بوستجريس_سيرفير_ينسور_بوستجريس_رونينج` | `embedded_postgres.postgres_server.PostgresServer.ensure_postgres_running` |
| `يمبيديد_بوستجريس_بوستجريس_سيرفير_جلب_سيرفير` | `embedded_postgres.postgres_server.get_server` |
| `يمبيديد_بوستجريس_وتيلس_بروسيس_هل_رونينج` | `embedded_postgres.utils.process_is_running` |
| `يمبيديد_بوستجريس_وتيلس_بوستماستير_معلومات` | `embedded_postgres.utils.PostmasterInfo` |
| `يمبيديد_بوستجريس_وتيلس_بوستماستير_معلومات_اقرأ_فروم_بجداتا` | `embedded_postgres.utils.PostmasterInfo.read_from_pgdata` |
| `يمبيديد_بوستجريس_وتيلس_بوستماستير_معلومات_جلب_وري` | `embedded_postgres.utils.PostmasterInfo.get_uri` |
| `يمبيديد_بوستجريس_وتيلس_بوستماستير_معلومات_هل_رونينج` | `embedded_postgres.utils.PostmasterInfo.is_running` |
| `يمبيديد_بوستجريس_وتيلس_جد_سويتابل_بورت` | `embedded_postgres.utils.find_suitable_port` |
| `يمبيديد_بوستجريس_وتيلس_جد_سويتابل_سوكيت_دير` | `embedded_postgres.utils.find_suitable_socket_dir` |
| `يمبيديد_بوستجريس_وتيلس_ديسك_قائمة` | `embedded_postgres.utils.DiskList` |
| `يمبيديد_بوستجريس_وتيلس_ديسك_قائمة_بوت` | `embedded_postgres.utils.DiskList.put` |
| `يمبيديد_بوستجريس_وتيلس_ديسك_قائمة_جلب` | `embedded_postgres.utils.DiskList.get` |
| `يمبيديد_بوستجريس_وتيلس_ديسك_قائمة_جلب_اند_أضف` | `embedded_postgres.utils.DiskList.get_and_add` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-embedded_postgres/issues) ومعاه الكود ورسالة الخطأ.
