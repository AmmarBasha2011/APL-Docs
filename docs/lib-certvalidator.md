Last updated: 2026-12-08

# مكتبة certvalidator

مكتبة certvalidator للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `certvalidator`.

حزمة Python: [`certvalidator`](https://pypi.org/project/certvalidator/). الرخصة: PSF-2.0. الريبو: [apl-certvalidator](https://github.com/AmmarBasha2011/apl-certvalidator).

## التثبيت

```
عمار مكتبة تحميل certvalidator
```

## الاستخدام

```apl
استورد certvalidator
```

## الكلمات اللي بتضيفها

**54 عنصراً عربياً** (الدوال: 54، الثوابت: 0).

| الكلمة | بتقابل |
|---|---|
| `سيرتفاليداتور_ريجيستري_سيرتيفيكات_ريجيستري` | `certvalidator.registry.CertificateRegistry` |
| `سيرتفاليداتور_ريجيستري_سيرتيفيكات_ريجيستري_أضف_وثير_سيرت` | `certvalidator.registry.CertificateRegistry.add_other_cert` |
| `سيرتفاليداتور_ريجيستري_سيرتيفيكات_ريجيستري_بويلد_باثس` | `certvalidator.registry.CertificateRegistry.build_paths` |
| `سيرتفاليداتور_ريجيستري_سيرتيفيكات_ريجيستري_ريتريف_حسب_اسم` | `certvalidator.registry.CertificateRegistry.retrieve_by_name` |
| `سيرتفاليداتور_ريجيستري_سيرتيفيكات_ريجيستري_ريتريف_حسب_مفتاح_يدينتيفير` | `certvalidator.registry.CertificateRegistry.retrieve_by_key_identifier` |
| `سيرتفاليداتور_ريجيستري_سيرتيفيكات_ريجيستري_هل_كا` | `certvalidator.registry.CertificateRegistry.is_ca` |
| `سيرتفاليداتور_سيرتيفيكات_فاليداتور` | `certvalidator.CertificateValidator` |
| `سيرتفاليداتور_سيرتيفيكات_فاليداتور_فاليدات_تلس` | `certvalidator.CertificateValidator.validate_tls` |
| `سيرتفاليداتور_سيرتيفيكات_فاليداتور_فاليدات_وساج` | `certvalidator.CertificateValidator.validate_usage` |
| `سيرتفاليداتور_فاليدات_بوليسي_تري_روت` | `certvalidator.validate.PolicyTreeRoot` |
| `سيرتفاليداتور_فاليدات_بوليسي_تري_روت_أضف_تشيلد` | `certvalidator.validate.PolicyTreeRoot.add_child` |
| `سيرتفاليداتور_فاليدات_بوليسي_تري_روت_احذف_تشيلد` | `certvalidator.validate.PolicyTreeRoot.remove_child` |
| `سيرتفاليداتور_فاليدات_بوليسي_تري_روت_عند_ديبث` | `certvalidator.validate.PolicyTreeRoot.at_depth` |
| `سيرتفاليداتور_فاليدات_بوليسي_تري_روت_والك_وب` | `certvalidator.validate.PolicyTreeRoot.walk_up` |
| `سيرتفاليداتور_فاليدات_بوليسي_تري_نود` | `certvalidator.validate.PolicyTreeNode` |
| `سيرتفاليداتور_فاليدات_فاليدات_تلس_هوستنام` | `certvalidator.validate.validate_tls_hostname` |
| `سيرتفاليداتور_فاليدات_فاليدات_مسار` | `certvalidator.validate.validate_path` |
| `سيرتفاليداتور_فاليدات_فاليدات_وساج` | `certvalidator.validate.validate_usage` |
| `سيرتفاليداتور_فاليدات_فيريفي_كرل` | `certvalidator.validate.verify_crl` |
| `سيرتفاليداتور_فاليدات_فيريفي_وكسب_ريسبونس` | `certvalidator.validate.verify_ocsp_response` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-certvalidator/issues) ومعاه الكود ورسالة الخطأ.
