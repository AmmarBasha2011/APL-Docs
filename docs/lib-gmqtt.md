Last updated: 2026-12-08

# مكتبة gmqtt

مكتبة gmqtt للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `gmqtt`.

حزمة Python: [`gmqtt`](https://pypi.org/project/gmqtt/). الرخصة: PSF-2.0. الريبو: [apl-gmqtt](https://github.com/AmmarBasha2011/apl-gmqtt).

## التثبيت

```
عمار مكتبة تحميل gmqtt
```

## الاستخدام

```apl
استورد gmqtt
```

## الكلمات اللي بتضيفها

**192 عنصراً عربياً** (الدوال: 101، الثوابت: 91).

| الكلمة | بتقابل |
|---|---|
| `جمقت_ستوراج_بيرسيستينت_ستوراج` | `gmqtt.storage.PersistentStorage` |
| `جمقت_ستوراج_بيرسيستينت_ستوراج_احذف_ميساج_حسب_ميد` | `gmqtt.storage.PersistentStorage.remove_message_by_mid` |
| `جمقت_ستوراج_بيرسيستينت_ستوراج_امسح` | `gmqtt.storage.PersistentStorage.clear` |
| `جمقت_ستوراج_بيرسيستينت_ستوراج_انتظار_يمبتي` | `gmqtt.storage.PersistentStorage.wait_empty` |
| `جمقت_ستوراج_بيرسيستينت_ستوراج_بوش_ميساج` | `gmqtt.storage.PersistentStorage.push_message` |
| `جمقت_ستوراج_بيرسيستينت_ستوراج_جلب_كل` | `gmqtt.storage.PersistentStorage.get_all` |
| `جمقت_سوبسكريبتيون_سوبسكريبتيون` | `gmqtt.subscription.Subscription` |
| `جمقت_سوبسكريبتيون_سوبسكريبتيونس_هاندلير_ميكسين` | `gmqtt.subscription.SubscriptionsHandlerMixin` |
| `جمقت_سوبسكريبتيون_سوبسكريبتيونس_هاندلير_ميكسين_حدّث_سوبسكريبتيونس_ويث_سوبسكريبتيون_ور_توبيك` | `gmqtt.subscription.SubscriptionsHandlerMixin.update_subscriptions_with_subscription_or_topic` |
| `جمقت_سوبسكريبتيون_سوبسكريبتيونس_هاندلير_ميكسين_ريسوبسكريب` | `gmqtt.subscription.SubscriptionsHandlerMixin.resubscribe` |
| `جمقت_سوبسكريبتيون_سوبسكريبتيونس_هاندلير_ميكسين_سوبسكريب` | `gmqtt.subscription.SubscriptionsHandlerMixin.subscribe` |
| `جمقت_سوبسكريبتيون_سوبسكريبتيونس_هاندلير_ميكسين_ونسوبسكريب` | `gmqtt.subscription.SubscriptionsHandlerMixin.unsubscribe` |
| `جمقت_كلينت_كلينت` | `gmqtt.client.Client` |
| `جمقت_كلينت_كلينت_إيقاف_ريكونيكت` | `gmqtt.client.Client.stop_reconnect` |
| `جمقت_كلينت_كلينت_بوبليش` | `gmqtt.client.Client.publish` |
| `جمقت_كلينت_كلينت_جلب_سوبسكريبتيون_حسب_يدينتيفير` | `gmqtt.client.Client.get_subscription_by_identifier` |
| `جمقت_كلينت_كلينت_ديسكونيكت` | `gmqtt.client.Client.disconnect` |
| `جمقت_كلينت_كلينت_ريكونيكت` | `gmqtt.client.Client.reconnect` |
| `جمقت_كلينت_كلينت_ضبط_إعداد` | `gmqtt.client.Client.set_config` |
| `جمقت_كلينت_كلينت_ضبط_اوث_كريدينتيالس` | `gmqtt.client.Client.set_auth_credentials` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-gmqtt/issues) ومعاه الكود ورسالة الخطأ.
