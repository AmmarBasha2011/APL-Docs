Last updated: 2026-12-08

# مكتبة effdet

مكتبة effdet للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `effdet`.

حزمة Python: [`effdet`](https://pypi.org/project/effdet/). الرخصة: PSF-2.0. الريبو: [apl-effdet](https://github.com/AmmarBasha2011/apl-effdet).

## التثبيت

```
عمار مكتبة تحميل effdet
```

## الاستخدام

```apl
استورد effdet
```

## الكلمات اللي بتضيفها

**270 عنصراً عربياً** (الدوال: 258، الثوابت: 12).

| الكلمة | بتقابل |
|---|---|
| `يفديت_إعداد_إعداد_وتيلس_ضبط_إعداد_ريدونلي` | `effdet.config.config_utils.set_config_readonly` |
| `يفديت_إعداد_إعداد_وتيلس_ضبط_إعداد_وريتيبل` | `effdet.config.config_utils.set_config_writeable` |
| `يفديت_إعداد_ترين_إعداد_افتراضي_ديتيكتيون_ترين_إعداد` | `effdet.config.train_config.default_detection_train_config` |
| `يفديت_إعداد_فبن_إعداد_بانفبن_إعداد` | `effdet.config.fpn_config.panfpn_config` |
| `يفديت_إعداد_فبن_إعداد_بيفبن_إعداد` | `effdet.config.fpn_config.bifpn_config` |
| `يفديت_إعداد_فبن_إعداد_جلب_فبن_إعداد` | `effdet.config.fpn_config.get_fpn_config` |
| `يفديت_إعداد_فبن_إعداد_كوفبن_إعداد` | `effdet.config.fpn_config.qufpn_config` |
| `يفديت_إعداد_موديل_إعداد_افتراضي_ديتيكتيون_موديل_كونفيجس` | `effdet.config.model_config.default_detection_model_configs` |
| `يفديت_إعداد_موديل_إعداد_جلب_يفيسينتديت_إعداد` | `effdet.config.model_config.get_efficientdet_config` |
| `يفديت_انتشورس_انتشور_لابيلير` | `effdet.anchors.AnchorLabeler` |
| `يفديت_انتشورس_انتشور_لابيلير_باتش_لابيل_انتشورس` | `effdet.anchors.AnchorLabeler.batch_label_anchors` |
| `يفديت_انتشورس_انتشور_لابيلير_لابيل_انتشورس` | `effdet.anchors.AnchorLabeler.label_anchors` |
| `يفديت_انتشورس_انتشورس` | `effdet.anchors.Anchors` |
| `يفديت_انتشورس_انتشورس_جلب_انتشورس_بير_لوكاتيون` | `effdet.anchors.Anchors.get_anchors_per_location` |
| `يفديت_انتشورس_انتشورس_فروم_إعداد` | `effdet.anchors.Anchors.from_config` |
| `يفديت_انتشورس_جلب_فيت_سيزيس` | `effdet.anchors.get_feat_sizes` |
| `يفديت_انتشورس_جينيرات_ديتيكتيونس` | `effdet.anchors.generate_detections` |
| `يفديت_انتشورس_ديكود_بوكس_اوتبوتس` | `effdet.anchors.decode_box_outputs` |
| `يفديت_انتشورس_كليب_بوكسيس_كسيكسي` | `effdet.anchors.clip_boxes_xyxy` |
| `يفديت_بيانات_بارسيرس_بارسير_إعداد_افتح_يماجيس_بارسير_كفج` | `effdet.data.parsers.parser_config.OpenImagesParserCfg` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-effdet/issues) ومعاه الكود ورسالة الخطأ.
