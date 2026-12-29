Last updated: 2026-12-08

# مكتبة s3pathlib

مكتبة s3pathlib للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `s3pathlib`.

حزمة Python: [`s3pathlib`](https://pypi.org/project/s3pathlib/). الرخصة: PSF-2.0. الريبو: [apl-s3pathlib](https://github.com/AmmarBasha2011/apl-s3pathlib).

## التثبيت

```
عمار مكتبة تحميل s3pathlib
```

## الاستخدام

```apl
استورد s3pathlib
```

## الكلمات اللي بتضيفها

**202 عنصراً عربياً** (الدوال: 198، الثوابت: 4).

| الكلمة | بتقابل |
|---|---|
| `س_اوس_كونتيكست` | `s3pathlib.aws.Context` |
| `س_اوس_كونتيكست_اتاتش_بوتو_سيسيون` | `s3pathlib.aws.Context.attach_boto_session` |
| `س_اوس_كونتيكست_اتاتش_س_3_كلينت` | `s3pathlib.aws.Context.attach_s3_client` |
| `س_اوس_كونتيكست_اتاتش_ستس_كلينت` | `s3pathlib.aws.Context.attach_sts_client` |
| `س_3_باثليب_بيتير_كلينت_احذف_وبجيكت_احذف_دير` | `s3pathlib.better_client.delete_object.delete_dir` |
| `س_3_باثليب_بيتير_كلينت_احذف_وبجيكت_احذف_وبجيكت` | `s3pathlib.better_client.delete_object.delete_object` |
| `س_3_باثليب_بيتير_كلينت_احذف_وبجيكت_احذف_وبجيكت_فيرسيونس` | `s3pathlib.better_client.delete_object.delete_object_versions` |
| `س_3_باثليب_بيتير_كلينت_تاجينج_حدّث_بوكيت_تاجينج` | `s3pathlib.better_client.tagging.update_bucket_tagging` |
| `س_3_باثليب_بيتير_كلينت_تاجينج_حدّث_وبجيكت_تاجينج` | `s3pathlib.better_client.tagging.update_object_tagging` |
| `س_3_باثليب_بيتير_كلينت_رأس_بوكيت_هل_بوكيت_يكسيستس` | `s3pathlib.better_client.head_bucket.is_bucket_exists` |
| `س_3_باثليب_بيتير_كلينت_رأس_وبجيكت_رأس_وبجيكت` | `s3pathlib.better_client.head_object.head_object` |
| `س_3_باثليب_بيتير_كلينت_رأس_وبجيكت_هل_وبجيكت_يكسيستس` | `s3pathlib.better_client.head_object.is_object_exists` |
| `س_3_باثليب_بيتير_كلينت_قائمة_وبجيكت_فيرسيونس_احذف_ماركير_ينتري_نوع_ديف_يتيربروكسي` | `s3pathlib.better_client.list_object_versions.DeleteMarkerEntryTypeDefIterproxy` |
| `س_3_باثليب_بيتير_كلينت_قائمة_وبجيكت_فيرسيونس_باجينات_قائمة_وبجيكت_فيرسيونس` | `s3pathlib.better_client.list_object_versions.paginate_list_object_versions` |
| `س_3_باثليب_بيتير_كلينت_قائمة_وبجيكت_فيرسيونس_قائمة_وبجيكت_فيرسيونس_اوتبوت_نوع_ديف_يتيربروكسي` | `s3pathlib.better_client.list_object_versions.ListObjectVersionsOutputTypeDefIterproxy` |
| `س_3_باثليب_بيتير_كلينت_قائمة_وبجيكت_فيرسيونس_قائمة_وبجيكت_فيرسيونس_اوتبوت_نوع_ديف_يتيربروكسي_احذف_ماركيرس` | `s3pathlib.better_client.list_object_versions.ListObjectVersionsOutputTypeDefIterproxy.delete_markers` |
| `س_3_باثليب_بيتير_كلينت_قائمة_وبجيكت_فيرسيونس_قائمة_وبجيكت_فيرسيونس_اوتبوت_نوع_ديف_يتيربروكسي_فيرسيونس` | `s3pathlib.better_client.list_object_versions.ListObjectVersionsOutputTypeDefIterproxy.versions` |
| `س_3_باثليب_بيتير_كلينت_قائمة_وبجيكت_فيرسيونس_قائمة_وبجيكت_فيرسيونس_اوتبوت_نوع_ديف_يتيربروكسي_فيرسيونس_اند_احذف_ماركيرس_اند_كومون_بريفيكسيس` | `s3pathlib.better_client.list_object_versions.ListObjectVersionsOutputTypeDefIterproxy.versions_and_delete_markers_and_common_prefixes` |
| `س_3_باثليب_بيتير_كلينت_قائمة_وبجيكت_فيرسيونس_قائمة_وبجيكت_فيرسيونس_اوتبوت_نوع_ديف_يتيربروكسي_كرر_مفتاح_اند_فيرسيون` | `s3pathlib.better_client.list_object_versions.ListObjectVersionsOutputTypeDefIterproxy.iterate_key_and_version` |
| `س_3_باثليب_بيتير_كلينت_قائمة_وبجيكت_فيرسيونس_قائمة_وبجيكت_فيرسيونس_اوتبوت_نوع_ديف_يتيربروكسي_كومون_بريفيكسيس` | `s3pathlib.better_client.list_object_versions.ListObjectVersionsOutputTypeDefIterproxy.common_prefixes` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-s3pathlib/issues) ومعاه الكود ورسالة الخطأ.
