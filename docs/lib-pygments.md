Last updated: 2026-12-05

# مكتبة pygments

تلوين الكود وإبراز الصياغة.

التصنيف: نصوص. حزمة Python: [`pygments`](https://pypi.org/project/pygments/). الريبو: [apl-pygments](https://github.com/AmmarBasha2011/apl-pygments).

## التثبيت

```
عمار مكتبة تحميل pygments
```

## مثال كامل

المثال ده اتشغّل فعلاً، والنتيجة تحته هي اللي طلعت (2026-12-05).

```
استورد pygments
من pygments.formatters استورد TerminalFormatter
كود = "def hi():\n    return 1\n"
ليكسر = بيجمنتس_ليكسيرس_جلب_ليكسير_حسب_اسم("python")
اطبع(repr(بيجمنتس_هيغليغت(كود, ليكسر, TerminalFormatter())[:40]))
```

## النتيجة

```
'\x1b[34mdef\x1b[39;49;00m\x1b[37m \x1b[39;49;00m\x1b[32'
```

## كلمات من المكتبة

| الكلمة | بتقابل |
|---|---|
| `بيجمنتس_ليكس` | `pygments.lex` |
| `بيجمنتس_فورمات` | `pygments.format` |
| `بيجمنتس_هيغليغت` | `pygments.highlight` |
| `بيجمنتس_ستيل_ستيل` | `pygments.style.Style` |
| `بيجمنتس_ليكسير_كلمات` | `pygments.lexer.words` |
| `بيجمنتس_ليكسير_ليكسير` | `pygments.lexer.Lexer` |
| `بيجمنتس_ليكسير_وسينج` | `pygments.lexer.using` |
| `بيجمنتس_وتيل_فوتور` | `pygments.util.Future` |
| `بيجمنتس_كمدلين_مين` | `pygments.cmdline.main` |
| `بيجمنتس_صفّي_صفّي` | `pygments.filter.Filter` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-pygments/issues) ومعاه الكود ورسالة الخطأ.
