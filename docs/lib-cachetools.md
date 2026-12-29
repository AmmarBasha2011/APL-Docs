Last updated: 2026-12-05

# مكتبة cachetools

تخزين مؤقت لنتايج الدوال.

التصنيف: أدوات. حزمة Python: [`cachetools`](https://pypi.org/project/cachetools/). الريبو: [apl-cachetools](https://github.com/AmmarBasha2011/apl-cachetools).

## التثبيت

```
عمار مكتبة تحميل cachetools
```

## مثال كامل

المثال ده اتشغّل فعلاً، والنتيجة تحته هي اللي طلعت (2026-12-05).

```
استورد cachetools
عداد = [0]
دالة مربع(ن):
    عداد[0] += 1
    ارجع ن * ن
مخزّنة = كاش_تولز_مخزّن(cachetools.LRUCache(maxsize=10))(مربع)
اطبع(مخزّنة(4), مخزّنة(4), مخزّنة(4))
اطبع("اتحسبت كام مرة؟", عداد[0])
```

## النتيجة

```
16 16 16
 اتحسبت كام مرة؟ 1
```

## كلمات من المكتبة

| الكلمة | بتقابل |
|---|---|
| `كاش_تولز_ذاكرة_مؤقتة` | `cachetools.Cache` |
| `كاش_تولز_مخزّن` | `cachetools.cached` |
| `كاش_تولز_RR_ذاكرة_مؤقتة` | `cachetools.RRCache` |
| `كاش_تولز_LFU_ذاكرة_مؤقتة` | `cachetools.LFUCache` |
| `كاش_تولز_LRU_ذاكرة_مؤقتة` | `cachetools.LRUCache` |
| `كاش_تولز_TTL_ذاكرة_مؤقتة` | `cachetools.TTLCache` |
| `كاش_تولز_FIFO_ذاكرة_مؤقتة` | `cachetools.FIFOCache` |
| `كاش_تولز_TLRU_ذاكرة_مؤقتة` | `cachetools.TLRUCache` |
| `كاش_تولز_ذاكرة_مؤقتة_معلومات` | `cachetools.CacheInfo` |
| `كاش_تولز_طريقة_مخزّنة` | `cachetools.cachedmethod` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-cachetools/issues) ومعاه الكود ورسالة الخطأ.
