Last updated: 2026-12-08

# مكتبة opentimestamps_client

مكتبة otsclient للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `otsclient`.

حزمة Python: [`opentimestamps-client`](https://pypi.org/project/opentimestamps-client/). الرخصة: PSF-2.0. الريبو: [apl-opentimestamps_client](https://github.com/AmmarBasha2011/apl-opentimestamps_client).

## التثبيت

```
عمار مكتبة تحميل opentimestamps_client
```

## الاستخدام

```apl
استورد otsclient
```

## الكلمات اللي بتضيفها

**35 عنصراً عربياً** (الدوال: 30، الثوابت: 5).

| الكلمة | بتقابل |
|---|---|
| `وتسكلينت_ارجس_بارس_وتس_ارجس` | `otsclient.args.parse_ots_args` |
| `وتسكلينت_ارجس_ماك_كومون_خيارات_ارج_بارسير` | `otsclient.args.make_common_options_arg_parser` |
| `وتسكلينت_ارجس_هاندل_كومون_خيارات` | `otsclient.args.handle_common_options` |
| `وتسكلينت_جيت_اكتب_اسي_ارموريد` | `otsclient.git.write_ascii_armored` |
| `وتسكلينت_جيت_جبج_غلاف_مين` | `otsclient.git_gpg_wrapper.main` |
| `وتسكلينت_جيت_جد_ستامب_بدء` | `otsclient.git.find_stamp_start` |
| `وتسكلينت_جيت_ديسيرياليز_اسي_ارموريد_تيميستامب` | `otsclient.git.deserialize_ascii_armored_timestamp` |
| `وتسكلينت_جيت_هاش_سيجنيد_كوميت` | `otsclient.git.hash_signed_commit` |
| `وتسكلينت_جيت_يكستراكت_سيج_فروم_جيت_كوميت` | `otsclient.git.extract_sig_from_git_commit` |
| `وتسكلينت_ذاكرة_مؤقتة_تيميستامب_ذاكرة_مؤقتة` | `otsclient.cache.TimestampCache` |
| `وتسكلينت_ذاكرة_مؤقتة_تيميستامب_ذاكرة_مؤقتة_ميرج` | `otsclient.cache.TimestampCache.merge` |
| `وتسكلينت_كمدس_إنشاء_تيميستامب` | `otsclient.cmds.create_timestamp` |
| `وتسكلينت_كمدس_برون_تري` | `otsclient.cmds.prune_tree` |
| `وتسكلينت_كمدس_برون_تيميستامب` | `otsclient.cmds.prune_timestamp` |
| `وتسكلينت_كمدس_برون_كوماند` | `otsclient.cmds.prune_command` |
| `وتسكلينت_كمدس_تجاهل_اتيستاتيونس` | `otsclient.cmds.discard_attestations` |
| `وتسكلينت_كمدس_تجاهل_سوبوبتيمال` | `otsclient.cmds.discard_suboptimal` |
| `وتسكلينت_كمدس_جلب_تيميستامب_ويثين` | `otsclient.cmds.get_timestamp_within` |
| `وتسكلينت_كمدس_جيت_يكستراكت_كوماند` | `otsclient.cmds.git_extract_command` |
| `وتسكلينت_كمدس_ريموت_كاليندار` | `otsclient.cmds.remote_calendar` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-opentimestamps_client/issues) ومعاه الكود ورسالة الخطأ.
