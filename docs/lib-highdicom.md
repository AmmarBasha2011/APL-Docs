Last updated: 2026-12-08

# مكتبة highdicom

مكتبة highdicom للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `highdicom`.

حزمة Python: [`highdicom`](https://pypi.org/project/highdicom/). الرخصة: PSF-2.0. الريبو: [apl-highdicom](https://github.com/AmmarBasha2011/apl-highdicom).

## التثبيت

```
عمار مكتبة تحميل highdicom
```

## الاستخدام

```apl
استورد highdicom
```

## الكلمات اللي بتضيفها

**416 عنصراً عربياً** (الدوال: 411، الثوابت: 5).

| الكلمة | بتقابل |
|---|---|
| `هيغديكوم_أساس_SOP_كلاس` | `highdicom.base.SOPClass` |
| `هيغديكوم_أساس_SOP_كلاس_انسخ_باتينت_اند_ستودي_ينفورماتيون` | `highdicom.base.SOPClass.copy_patient_and_study_information` |
| `هيغديكوم_أساس_SOP_كلاس_انسخ_سبيسيمين_ينفورماتيون` | `highdicom.base.SOPClass.copy_specimen_information` |
| `هيغديكوم_أساس_كونتينت_كونتريبوتينج_يكويبمينت` | `highdicom.base_content.ContributingEquipment` |
| `هيغديكوم_أساس_كونتينت_كونتريبوتينج_يكويبمينت_فور_هيغديكوم` | `highdicom.base_content.ContributingEquipment.for_highdicom` |
| `هيغديكوم_أساس_كونتينت_كونتريبوتينج_يكويبمينت_فور_يماج_اكويسيتيون` | `highdicom.base_content.ContributingEquipment.for_image_acquisition` |
| `هيغديكوم_ان_سوب_انريد` | `highdicom.ann.sop.annread` |
| `هيغديكوم_ان_سوب_ميكروسكوبي_بولك_سيمبل_انوتاتيونس` | `highdicom.ann.sop.MicroscopyBulkSimpleAnnotations` |
| `هيغديكوم_ان_سوب_ميكروسكوبي_بولك_سيمبل_انوتاتيونس_جلب_انوتاتيون_جراوبس` | `highdicom.ann.sop.MicroscopyBulkSimpleAnnotations.get_annotation_groups` |
| `هيغديكوم_ان_سوب_ميكروسكوبي_بولك_سيمبل_انوتاتيونس_جلب_انوتاتيون_جمّع` | `highdicom.ann.sop.MicroscopyBulkSimpleAnnotations.get_annotation_group` |
| `هيغديكوم_ان_سوب_ميكروسكوبي_بولك_سيمبل_انوتاتيونس_فروم_داتاسيت` | `highdicom.ann.sop.MicroscopyBulkSimpleAnnotations.from_dataset` |
| `هيغديكوم_ان_كونتينت_انوتاتيد_بروبيرتي_نوع` | `highdicom.ann.content.AnnotatedPropertyType` |
| `هيغديكوم_ان_كونتينت_انوتاتيون_جمّع` | `highdicom.ann.content.AnnotationGroup` |
| `هيغديكوم_ان_كونتينت_انوتاتيون_جمّع_جلب_جرافيك_بيانات` | `highdicom.ann.content.AnnotationGroup.get_graphic_data` |
| `هيغديكوم_ان_كونتينت_انوتاتيون_جمّع_جلب_كورديناتيس` | `highdicom.ann.content.AnnotationGroup.get_coordinates` |
| `هيغديكوم_ان_كونتينت_انوتاتيون_جمّع_جلب_ميسوريمينتس` | `highdicom.ann.content.AnnotationGroup.get_measurements` |
| `هيغديكوم_ان_كونتينت_انوتاتيون_جمّع_فروم_داتاسيت` | `highdicom.ann.content.AnnotationGroup.from_dataset` |
| `هيغديكوم_ان_كونتينت_ميسوريمينتس` | `highdicom.ann.content.Measurements` |
| `هيغديكوم_ان_كونتينت_ميسوريمينتس_جلب_قيم` | `highdicom.ann.content.Measurements.get_values` |
| `هيغديكوم_ان_كونتينت_ميسوريمينتس_فروم_داتاسيت` | `highdicom.ann.content.Measurements.from_dataset` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-highdicom/issues) ومعاه الكود ورسالة الخطأ.
