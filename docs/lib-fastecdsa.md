Last updated: 2026-12-08

# مكتبة fastecdsa

مكتبة fastecdsa للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `fastecdsa`.

حزمة Python: [`fastecdsa`](https://pypi.org/project/fastecdsa/). الرخصة: PSF-2.0. الريبو: [apl-fastecdsa](https://github.com/AmmarBasha2011/apl-fastecdsa).

## التثبيت

```
عمار مكتبة تحميل fastecdsa
```

## الاستخدام

```apl
استورد fastecdsa
```

## الكلمات اللي بتضيفها

**78 عنصراً عربياً** (الدوال: 59، الثوابت: 19).

| الكلمة | بتقابل |
|---|---|
| `فاستيكدسا_بينتشمارك_سيجن_اند_فيريفي` | `fastecdsa.benchmark.sign_and_verify` |
| `فاستيكدسا_بينتشمارك_سيجن_اند_فيريفي_يد_25519` | `fastecdsa.benchmark.sign_and_verify_ed25519` |
| `فاستيكدسا_بينتشمارك_سيجن_اند_فيريفي_يد_448` | `fastecdsa.benchmark.sign_and_verify_ed448` |
| `فاستيكدسا_بينتشمارك_شغّل` | `fastecdsa.benchmark.run` |
| `فاستيكدسا_روست_يد_25519_فاست_فيريفي` | `fastecdsa.rust.ed25519_fast_verify` |
| `فاستيكدسا_روست_يد_448_فاست_فيريفي` | `fastecdsa.rust.ed448_fast_verify` |
| `فاستيكدسا_كورف_جلب_كورف_حسب_ويد` | `fastecdsa.curve.get_curve_by_oid` |
| `فاستيكدسا_مفاتيح_جلب_بوبليك_مفاتيح_فروم_سيج` | `fastecdsa.keys.get_public_keys_from_sig` |
| `فاستيكدسا_مفاتيح_جلب_بوبليك_مفتاح` | `fastecdsa.keys.get_public_key` |
| `فاستيكدسا_مفاتيح_جين_بريفات_مفتاح` | `fastecdsa.keys.gen_private_key` |
| `فاستيكدسا_مفاتيح_جين_كيبير` | `fastecdsa.keys.gen_keypair` |
| `فاستيكدسا_مفاتيح_جين_يد_25519_كيبير` | `fastecdsa.keys.gen_ed25519_keypair` |
| `فاستيكدسا_مفاتيح_جين_يد_448_كيبير` | `fastecdsa.keys.gen_ed448_keypair` |
| `فاستيكدسا_مفاتيح_يكسبورت_بريفات_مفتاح` | `fastecdsa.keys.export_private_key` |
| `فاستيكدسا_مفاتيح_يكسبورت_بوبليك_مفتاح` | `fastecdsa.keys.export_public_key` |
| `فاستيكدسا_مفاتيح_يمبورت_بريفات_مفتاح` | `fastecdsa.keys.import_private_key` |
| `فاستيكدسا_مفاتيح_يمبورت_بوبليك_مفتاح` | `fastecdsa.keys.import_public_key` |
| `فاستيكدسا_وتيل_رفك6979` | `fastecdsa.util.RFC6979` |
| `فاستيكدسا_وتيل_رفك6979_جين_نونك` | `fastecdsa.util.RFC6979.gen_nonce` |
| `فاستيكدسا_وتيل_مود_سقرت` | `fastecdsa.util.mod_sqrt` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-fastecdsa/issues) ومعاه الكود ورسالة الخطأ.
