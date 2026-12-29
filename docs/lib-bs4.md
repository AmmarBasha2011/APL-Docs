Last updated: 2026-12-05

# مكتبة bs4

قراءة صفحات HTML واستخراج النصوص والروابط منها.

التصنيف: ويب. حزمة Python: [`beautifulsoup4`](https://pypi.org/project/beautifulsoup4/). الريبو: [apl-bs4](https://github.com/AmmarBasha2011/apl-bs4).

## التثبيت

```
عمار مكتبة تحميل bs4
```

## مثال كامل

المثال ده اتشغّل فعلاً، والنتيجة تحته هي اللي طلعت (2026-12-05).

```
من bs4 استورد BeautifulSoup
حساء = BeautifulSoup("<html><body><h1>أهلاً</h1><a href='/x'>رابط</a></body></html>", "html.parser")
اطبع(حساء.h1.text)
اطبع(حساء.a["href"])
```

## النتيجة

```
أهلاً
/x
```

## كلمات من المكتبة

| الكلمة | بتقابل |
|---|---|
| `بيوتيفول_بيوتيفول_ساوب` | `bs4.BeautifulSoup` |
| `بيوتيفول_بيوتيفول_ستون_ساوب` | `bs4.BeautifulStoneSoup` |
| `بيوتيفول_كس_CSS` | `bs4.css.CSS` |
| `بيوتيفول_يليمينت_تاج` | `bs4.element.Tag` |
| `بيوتيفول_بويلدير_XML` | `bs4.builder.XML` |
| `بيوتيفول_بويلدير_FAST` | `bs4.builder.FAST` |
| `بيوتيفول_بويلدير_HTML` | `bs4.builder.HTML` |
| `بيوتيفول_دياجنوس_ردوك` | `bs4.diagnose.rdoc` |
| `بيوتيفول_يليمينت_C_بيانات` | `bs4.element.CData` |
| `بيوتيفول_دياجنوس_رورد` | `bs4.diagnose.rword` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-bs4/issues) ومعاه الكود ورسالة الخطأ.
