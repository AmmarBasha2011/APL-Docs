Last updated: 2026-12-05

# مكتبة typer

أدوات سطر أوامر من دوال عادية بتلميحات الأنواع.

التصنيف: سطر الأوامر. حزمة Python: [`typer`](https://pypi.org/project/typer/). الريبو: [apl-typer](https://github.com/AmmarBasha2011/apl-typer).

## التثبيت

```
عمار مكتبة تحميل typer
```

## مثال كامل

المثال ده اتشغّل فعلاً، والنتيجة تحته هي اللي طلعت (2026-12-05).

```
استورد typer
من typer.testing استورد CliRunner
تطبيق = typer.Typer()
@تطبيق.command()
دالة سلام(اسم: str, تكرار: int = 1):
    لكل _ في نطاق(تكرار):
        typer.echo(f"أهلاً يا {اسم}")
اطبع(CliRunner().invoke(تطبيق, ["عمار", "--تكرار", "2"]).output.strip())
```

## النتيجة

```
أهلاً يا عمار
أهلاً يا عمار
```

## كلمات من المكتبة

| الكلمة | بتقابل |
|---|---|
| `تايبر_كلي_دوكس` | `typer.cli.docs` |
| `تايبر_كلي_مين` | `typer.cli.main` |
| `تايبر_مين_شغّل` | `typer.main.run` |
| `تايبر_كلي_حالة` | `typer.cli.State` |
| `تايبر_مين_تيبير` | `typer.main.Typer` |
| `تايبر_كولورس_RED` | `typer.colors.RED` |
| `تايبر_مين_لاونتش` | `typer.main.launch` |
| `تايبر_كولورس_BLUE` | `typer.colors.BLUE` |
| `تايبر_كولورس_CYAN` | `typer.colors.CYAN` |
| `تايبر_كلي_رد_نداء` | `typer.cli.callback` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-typer/issues) ومعاه الكود ورسالة الخطأ.
