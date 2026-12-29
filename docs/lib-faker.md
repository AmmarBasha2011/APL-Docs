Last updated: 2026-12-05

# مكتبة faker

بيانات وهمية للاختبار: أسماء وبريد وعناوين.

التصنيف: بيانات. حزمة Python: [`faker`](https://pypi.org/project/faker/). الريبو: [apl-faker](https://github.com/AmmarBasha2011/apl-faker).

## التثبيت

```
عمار مكتبة تحميل faker
```

## مثال كامل

المثال ده اتشغّل فعلاً، والنتيجة تحته هي اللي طلعت (2026-12-05).

```
استورد faker
فيكر = faker.Faker("ar_EG")
faker.Faker.seed(1)
اطبع("اسم موجود؟", bool(فيكر.name()))
اطبع("بريد فيه @؟", "@" في فيكر.email())
```

## النتيجة

```
اسم موجود؟ True
 بريد فيه @؟ True
```

## كلمات من المكتبة

| الكلمة | بتقابل |
|---|---|
| `فيكر_بروكسي_فاكير` | `faker.proxy.Faker` |
| `فيكر_كلي_كوماند` | `faker.cli.Command` |
| `فيكر_كلي_برينت_دوك` | `faker.cli.print_doc` |
| `فيكر_تيبينج_كاونتري` | `faker.typing.Country` |
| `فيكر_فاكتوري_فاكتوري` | `faker.factory.Factory` |
| `فيكر_ديكود_ونيديكود` | `faker.decode.unidecode` |
| `فيكر_بروكسي_فريد_بروكسي` | `faker.proxy.UniqueProxy` |
| `فيكر_تيبينج_كريديت_كارد` | `faker.typing.CreditCard` |
| `فيكر_كلي_برينت_بروفيدير` | `faker.cli.print_provider` |
| `فيكر_بروكسي_وبتيونال_بروكسي` | `faker.proxy.OptionalProxy` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-faker/issues) ومعاه الكود ورسالة الخطأ.
