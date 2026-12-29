Last updated: 2026-12-05

# مكتبة lxml

قراءة وتعديل XML وHTML بسرعة عالية.

التصنيف: ويب. حزمة Python: [`lxml`](https://pypi.org/project/lxml/). الريبو: [apl-lxml](https://github.com/AmmarBasha2011/apl-lxml).

## التثبيت

```
عمار مكتبة تحميل lxml
```

## مثال كامل

المثال ده اتشغّل فعلاً، والنتيجة تحته هي اللي طلعت (2026-12-05).

```
من lxml استورد etree
جذر = etree.fromstring("<كتب><كتاب سنة='2020'>أ</كتاب><كتاب سنة='2024'>ب</كتاب></كتب>")
اطبع([ك.get("سنة") لكل ك في جذر.findall("كتاب")])
```

## النتيجة

```
['2020', '2024']
```

## كلمات من المكتبة

| الكلمة | بتقابل |
|---|---|
| `ال_اكس_ام_ال_جلب_تضمين` | `lxml.get_include` |
| `ال_اكس_ام_ال_يتري_DTD` | `lxml.etree.DTD` |
| `ال_اكس_ام_ال_هتمل_بارس` | `lxml.html.parse` |
| `ال_اكس_ام_ال_يتري_XSLT` | `lxml.etree.XSLT` |
| `ال_اكس_ام_ال_يتري_CDATA` | `lxml.etree.CDATA` |
| `ال_اكس_ام_ال_يتري_Q_اسم` | `lxml.etree.QName` |
| `ال_اكس_ام_ال_يتري_X_مسار` | `lxml.etree.XPath` |
| `ال_اكس_ام_ال_يتري_خطأ` | `lxml.etree.Error` |
| `ال_اكس_ام_ال_يتري_DEBUG` | `lxml.etree.DEBUG` |
| `ال_اكس_ام_ال_ساكس_ساكس_خطأ` | `lxml.sax.SaxError` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-lxml/issues) ومعاه الكود ورسالة الخطأ.
