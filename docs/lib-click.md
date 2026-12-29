Last updated: 2026-12-05

# مكتبة click

بناء أدوات سطر أوامر بخيارات ووسائط.

التصنيف: سطر الأوامر. حزمة Python: [`click`](https://pypi.org/project/click/). الريبو: [apl-click](https://github.com/AmmarBasha2011/apl-click).

## التثبيت

```
عمار مكتبة تحميل click
```

## مثال كامل

المثال ده اتشغّل فعلاً، والنتيجة تحته هي اللي طلعت (2026-12-05).

```
استورد click
من click.testing استورد CliRunner
@click.command()
@click.option("--اسم", default="عالم")
دالة سلام(اسم):
    click.echo(f"أهلاً يا {اسم}")
اطبع(CliRunner().invoke(سلام, ["--اسم", "عمار"]).output.strip())
```

## النتيجة

```
أهلاً يا عمار
```

## كلمات من المكتبة

| الكلمة | بتقابل |
|---|---|
| `كليك_وتيلس_WIN` | `click.utils.WIN` |
| `كليك_أنواع_مسار` | `click.types.Path` |
| `كليك_أنواع_ملف` | `click.types.File` |
| `كليك_كور_باتش` | `click.core.batch` |
| `كليك_كور_جمّع` | `click.core.Group` |
| `كليك_وتيلس_يتشو` | `click.utils.echo` |
| `كليك_أنواع_صف` | `click.types.Tuple` |
| `كليك_تيرموي_يديت` | `click.termui.edit` |
| `كليك_كور_خيار` | `click.core.Option` |
| `كليك_أنواع_تشويك` | `click.types.Choice` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-click/issues) ومعاه الكود ورسالة الخطأ.
