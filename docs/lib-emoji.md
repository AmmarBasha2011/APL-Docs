Last updated: 2026-12-05

# مكتبة emoji

تحويل أسماء الإيموجي لرموز والعكس.

التصنيف: نصوص. حزمة Python: [`emoji`](https://pypi.org/project/emoji/). الريبو: [apl-emoji](https://github.com/AmmarBasha2011/apl-emoji).

## التثبيت

```
عمار مكتبة تحميل emoji
```

## مثال كامل

المثال ده اتشغّل فعلاً، والنتيجة تحته هي اللي طلعت (2026-12-05).

```
استورد emoji
اطبع(emoji.emojize("اعمل :thumbs_up: لـ APL"))
اطبع(emoji.demojize("😀"))
```

## النتيجة

```
اعمل 👍 لـ APL
:grinning_face:
```

## كلمات من المكتبة

| الكلمة | بتقابل |
|---|---|
| `ايموجي_كور_إعداد` | `emoji.core.config` |
| `ايموجي_كور_اناليز` | `emoji.core.analyze` |
| `ايموجي_كور_فيرسيون` | `emoji.core.version` |
| `ايموجي_كور_يموجيز` | `emoji.core.emojize` |
| `ايموجي_كور_ديموجيز` | `emoji.core.demojize` |
| `ايموجي_كور_هل_يموجي` | `emoji.core.is_emoji` |
| `ايموجي_توكينيزير_توكين` | `emoji.tokenizer.Token` |
| `ايموجي_كور_يموجي_قائمة` | `emoji.core.emoji_list` |
| `ايموجي_كور_يموجي_عدد` | `emoji.core.emoji_count` |
| `ايموجي_كور_بوريلي_يموجي` | `emoji.core.purely_emoji` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-emoji/issues) ومعاه الكود ورسالة الخطأ.
