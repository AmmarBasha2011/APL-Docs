Last updated: 2026-12-08

# مكتبة kuzu

مكتبة kuzu للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `kuzu`.

حزمة Python: [`kuzu`](https://pypi.org/project/kuzu/). الرخصة: PSF-2.0. الريبو: [apl-kuzu](https://github.com/AmmarBasha2011/apl-kuzu).

## التثبيت

```
عمار مكتبة تحميل kuzu
```

## الاستخدام

```apl
استورد kuzu
```

## الكلمات اللي بتضيفها

**56 عنصراً عربياً** (الدوال: 50، الثوابت: 6).

| الكلمة | بتقابل |
|---|---|
| `كوزو_أنواع_نوع` | `kuzu.types.Type` |
| `كوزو_اسينك_كونيكتيون_اسينك_كونيكتيون` | `kuzu.async_connection.AsyncConnection` |
| `كوزو_اسينك_كونيكتيون_اسينك_كونيكتيون_أغلق` | `kuzu.async_connection.AsyncConnection.close` |
| `كوزو_اسينك_كونيكتيون_اسينك_كونيكتيون_اكوير_كونيكتيون` | `kuzu.async_connection.AsyncConnection.acquire_connection` |
| `كوزو_اسينك_كونيكتيون_اسينك_كونيكتيون_بريبار` | `kuzu.async_connection.AsyncConnection.prepare` |
| `كوزو_اسينك_كونيكتيون_اسينك_كونيكتيون_ريليس_كونيكتيون` | `kuzu.async_connection.AsyncConnection.release_connection` |
| `كوزو_اسينك_كونيكتيون_اسينك_كونيكتيون_ضبط_كويري_مهلة` | `kuzu.async_connection.AsyncConnection.set_query_timeout` |
| `كوزو_اسينك_كونيكتيون_اسينك_كونيكتيون_يكسيكوت` | `kuzu.async_connection.AsyncConnection.execute` |
| `كوزو_بريباريد_ستاتيمينت_بريباريد_ستاتيمينت` | `kuzu.prepared_statement.PreparedStatement` |
| `كوزو_بريباريد_ستاتيمينت_بريباريد_ستاتيمينت_جلب_خطأ_ميساج` | `kuzu.prepared_statement.PreparedStatement.get_error_message` |
| `كوزو_بريباريد_ستاتيمينت_بريباريد_ستاتيمينت_هل_سوكسيس` | `kuzu.prepared_statement.PreparedStatement.is_success` |
| `كوزو_تورتش_جيوميتريك_نتيجة_كونفيرتير_تورتش_جيوميتريك_نتيجة_كونفيرتير` | `kuzu.torch_geometric_result_converter.TorchGeometricResultConverter` |
| `كوزو_تورتش_جيوميتريك_نتيجة_كونفيرتير_تورتش_جيوميتريك_نتيجة_كونفيرتير_جلب_اس_تورتش_جيوميتريك` | `kuzu.torch_geometric_result_converter.TorchGeometricResultConverter.get_as_torch_geometric` |
| `كوزو_داتاباس_داتاباس` | `kuzu.database.Database` |
| `كوزو_داتاباس_داتاباس_أغلق` | `kuzu.database.Database.close` |
| `كوزو_داتاباس_داتاباس_تشيك_فور_داتاباس_أغلق` | `kuzu.database.Database.check_for_database_close` |
| `كوزو_داتاباس_داتاباس_جلب_تورتش_جيوميتريك_ريموت_باكيند` | `kuzu.database.Database.get_torch_geometric_remote_backend` |
| `كوزو_داتاباس_داتاباس_جلب_ستوراج_فيرسيون` | `kuzu.database.Database.get_storage_version` |
| `كوزو_داتاباس_داتاباس_جلب_فيرسيون` | `kuzu.database.Database.get_version` |
| `كوزو_داتاباس_داتاباس_ينيت_داتاباس` | `kuzu.database.Database.init_database` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-kuzu/issues) ومعاه الكود ورسالة الخطأ.
