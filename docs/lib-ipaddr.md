Last updated: 2026-12-08

# مكتبة ipaddr

مكتبة ipaddr للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `ipaddr`.

حزمة Python: [`ipaddr`](https://pypi.org/project/ipaddr/). الرخصة: PSF-2.0. الريبو: [apl-ipaddr](https://github.com/AmmarBasha2011/apl-ipaddr).

## التثبيت

```
عمار مكتبة تحميل ipaddr
```

## الاستخدام

```apl
استورد ipaddr
```

## الكلمات اللي بتضيفها

**19 عنصراً عربياً** (الدوال: 17، الثوابت: 2).

| الكلمة | بتقابل |
|---|---|
| `يبادر_IP_ادريس` | `ipaddr.IPAddress` |
| `يبادر_IP_نيتورك` | `ipaddr.IPNetwork` |
| `يبادر_I_بف_4_ادريس` | `ipaddr.IPv4Address` |
| `يبادر_I_بف_4_نيتورك` | `ipaddr.IPv4Network` |
| `يبادر_I_بف_4_نيتورك_هل_RFC_1918` | `ipaddr.IPv4Network.IsRFC1918` |
| `يبادر_I_بف_4_نيتورك_هل_لوباك` | `ipaddr.IPv4Network.IsLoopback` |
| `يبادر_I_بف_4_نيتورك_هل_لينك_لوكال` | `ipaddr.IPv4Network.IsLinkLocal` |
| `يبادر_I_بف_4_نيتورك_هل_مولتيكاست` | `ipaddr.IPv4Network.IsMulticast` |
| `يبادر_I_بف_6_ادريس` | `ipaddr.IPv6Address` |
| `يبادر_I_بف_6_نيتورك` | `ipaddr.IPv6Network` |
| `يبادر_ادريس_قيمة_خطأ` | `ipaddr.AddressValueError` |
| `يبادر_اطوِ_ادريس_قائمة` | `ipaddr.collapse_address_list` |
| `يبادر_جلب_ميكسيد_نوع_مفتاح` | `ipaddr.get_mixed_type_key` |
| `يبادر_سوماريز_ادريس_مدى` | `ipaddr.summarize_address_range` |
| `يبادر_ف_4_صحيح_إلى_باكيد` | `ipaddr.v4_int_to_packed` |
| `يبادر_ف_6_صحيح_إلى_باكيد` | `ipaddr.v6_int_to_packed` |
| `يبادر_نيتماسك_قيمة_خطأ` | `ipaddr.NetmaskValueError` |
| `يبادر_يبف4لينجث` | `ipaddr.IPV4LENGTH` |
| `يبادر_يبف6لينجث` | `ipaddr.IPV6LENGTH` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-ipaddr/issues) ومعاه الكود ورسالة الخطأ.
