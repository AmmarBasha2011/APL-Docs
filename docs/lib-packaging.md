Last updated: 2026-12-05

# مكتبة packaging

مقارنة أرقام الإصدارات.

التصنيف: أدوات. حزمة Python: [`packaging`](https://pypi.org/project/packaging/). الريبو: [apl-packaging](https://github.com/AmmarBasha2011/apl-packaging).

## التثبيت

```
عمار مكتبة تحميل packaging
```

## مثال كامل

المثال ده اتشغّل فعلاً، والنتيجة تحته هي اللي طلعت (2026-12-05).

```
من packaging.version استورد Version
اطبع(Version("2.0.1") > Version("1.9.9"))
اطبع(Version("1.0.0rc1").is_prerelease)
```

## النتيجة

```
True
True
```

## كلمات من المكتبة

| الكلمة | بتقابل |
|---|---|
| `باكيجنج_تاجس_تاج` | `packaging.tags.Tag` |
| `باكيجنج_بيلوك_بيلوك` | `packaging.pylock.Pylock` |
| `باكيجنج_تاجس_سيس_تاجس` | `packaging.tags.sys_tags` |
| `باكيجنج_فيرسيون_بارس` | `packaging.version.parse` |
| `باكيجنج_بيلوك_باكاج` | `packaging.pylock.Package` |
| `باكيجنج_تاجس_بارس_تاج` | `packaging.tags.parse_tag` |
| `باكيجنج_ماركيرس_ماركير` | `packaging.markers.Marker` |
| `باكيجنج_فيرسيون_فيرسيون` | `packaging.version.Version` |
| `باكيجنج_بيلوك_باكاج_فكس` | `packaging.pylock.PackageVcs` |
| `باكيجنج_تاجس_جينيريك_تاجس` | `packaging.tags.generic_tags` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-packaging/issues) ومعاه الكود ورسالة الخطأ.
