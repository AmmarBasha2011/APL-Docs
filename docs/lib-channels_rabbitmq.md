Last updated: 2026-12-08

# مكتبة channels_rabbitmq

مكتبة channels_rabbitmq للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `channels_rabbitmq`.

حزمة Python: [`channels-rabbitmq`](https://pypi.org/project/channels-rabbitmq/). الرخصة: PSF-2.0. الريبو: [apl-channels_rabbitmq](https://github.com/AmmarBasha2011/apl-channels_rabbitmq).

## التثبيت

```
عمار مكتبة تحميل channels_rabbitmq
```

## الاستخدام

```apl
استورد channels_rabbitmq
```

## الكلمات اللي بتضيفها

**22 عنصراً عربياً** (الدوال: 22، الثوابت: 0).

| الكلمة | بتقابل |
|---|---|
| `تشانيلس_رابيتمق_ريدير_استهلك_ينتو_مولتي_كويوي_ونتيل_كونيكتيون_أغلق` | `channels_rabbitmq.reader.consume_into_multi_queue_until_connection_close` |
| `تشانيلس_رابيتمق_كور_رابيتمق_تشانيل_لير` | `channels_rabbitmq.core.RabbitmqChannelLayer` |
| `تشانيلس_رابيتمق_كور_رابيتمق_تشانيل_لير_أغلق` | `channels_rabbitmq.core.RabbitmqChannelLayer.close` |
| `تشانيلس_رابيتمق_كور_رابيتمق_تشانيل_لير_جديد_تشانيل` | `channels_rabbitmq.core.RabbitmqChannelLayer.new_channel` |
| `تشانيلس_رابيتمق_كور_رابيتمق_تشانيل_لير_جمّع_أضف` | `channels_rabbitmq.core.RabbitmqChannelLayer.group_add` |
| `تشانيلس_رابيتمق_كور_رابيتمق_تشانيل_لير_جمّع_تجاهل` | `channels_rabbitmq.core.RabbitmqChannelLayer.group_discard` |
| `تشانيلس_رابيتمق_كور_رابيتمق_تشانيل_لير_جمّع_سيند` | `channels_rabbitmq.core.RabbitmqChannelLayer.group_send` |
| `تشانيلس_رابيتمق_كور_رابيتمق_تشانيل_لير_ريسيف` | `channels_rabbitmq.core.RabbitmqChannelLayer.receive` |
| `تشانيلس_رابيتمق_كور_رابيتمق_تشانيل_لير_سيند` | `channels_rabbitmq.core.RabbitmqChannelLayer.send` |
| `تشانيلس_رابيتمق_مولتيكويوي_مولتي_كويوي` | `channels_rabbitmq.multiqueue.MultiQueue` |
| `تشانيلس_رابيتمق_مولتيكويوي_مولتي_كويوي_أغلق` | `channels_rabbitmq.multiqueue.MultiQueue.close` |
| `تشانيلس_رابيتمق_مولتيكويوي_مولتي_كويوي_انتهاء_لوكالي_ونتيل_كلوسيد` | `channels_rabbitmq.multiqueue.MultiQueue.expire_locally_until_closed` |
| `تشانيلس_رابيتمق_مولتيكويوي_مولتي_كويوي_بوت_نويت` | `channels_rabbitmq.multiqueue.MultiQueue.put_nowait` |
| `تشانيلس_رابيتمق_مولتيكويوي_مولتي_كويوي_جلب` | `channels_rabbitmq.multiqueue.MultiQueue.get` |
| `تشانيلس_رابيتمق_مولتيكويوي_مولتي_كويوي_جمّع_أضف` | `channels_rabbitmq.multiqueue.MultiQueue.group_add` |
| `تشانيلس_رابيتمق_مولتيكويوي_مولتي_كويوي_جمّع_تجاهل` | `channels_rabbitmq.multiqueue.MultiQueue.group_discard` |
| `تشانيلس_رابيتمق_وتيل_تشانيل_ريسيبينت` | `channels_rabbitmq.util.ChannelRecipient` |
| `تشانيلس_رابيتمق_وتيل_جاثير_ويثاوت_ليكينج` | `channels_rabbitmq.util.gather_without_leaking` |
| `تشانيلس_رابيتمق_وتيل_جمّع_ريسيبينت` | `channels_rabbitmq.util.GroupRecipient` |
| `تشانيلس_رابيتمق_وتيل_ديسيرياليز_ميساج` | `channels_rabbitmq.util.deserialize_message` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-channels_rabbitmq/issues) ومعاه الكود ورسالة الخطأ.
