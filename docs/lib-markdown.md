Last updated: 2026-12-05

# مكتبة markdown

تحويل نص Markdown لـHTML.

التصنيف: نصوص. حزمة Python: [`markdown`](https://pypi.org/project/markdown/). الريبو: [apl-markdown](https://github.com/AmmarBasha2011/apl-markdown).

## التثبيت

```
عمار مكتبة تحميل markdown
```

## مثال كامل

المثال ده اتشغّل فعلاً، والنتيجة تحته هي اللي طلعت (2026-12-05).

```
استورد markdown
اطبع(markdown.markdown("# عنوان\n\nنص **غامق** و*مائل*"))
```

## النتيجة

```
<h1>عنوان</h1>
<p>نص <strong>غامق</strong> و<em>مائل</em></p>
```

## كلمات من المكتبة

| الكلمة | بتقابل |
|---|---|
| `ماركداون_وتيل_ETX` | `markdown.util.ETX` |
| `ماركداون_وتيل_STX` | `markdown.util.STX` |
| `ماركداون_كور_ماركدون` | `markdown.core.Markdown` |
| `ماركداون_كور_ماركدون_2` | `markdown.core.markdown` |
| `ماركداون_وتيل_ريجيستري` | `markdown.util.Registry` |
| `ماركداون_وتيل_بروسيسور` | `markdown.util.Processor` |
| `ماركداون_وتيل_هتمل_ستاش` | `markdown.util.HtmlStash` |
| `ماركداون_وتيل_ديبريكاتيد` | `markdown.util.deprecated` |
| `ماركداون_وتيل_كود_يسكاب` | `markdown.util.code_escape` |
| `ماركداون_بلوكبارسير_حالة` | `markdown.blockparser.State` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-markdown/issues) ومعاه الكود ورسالة الخطأ.
