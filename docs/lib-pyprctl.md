Last updated: 2026-12-08

# مكتبة pyprctl

مكتبة pyprctl للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pyprctl`.

حزمة Python: [`pyprctl`](https://pypi.org/project/pyprctl/). الرخصة: PSF-2.0. الريبو: [apl-pyprctl](https://github.com/AmmarBasha2011/apl-pyprctl).

## التثبيت

```
عمار مكتبة تحميل pyprctl
```

## الاستخدام

```apl
استورد pyprctl
```

## الكلمات اللي بتضيفها

**100 عنصراً عربياً** (الدوال: 52، الثوابت: 48).

| الكلمة | بتقابل |
|---|---|
| `بيبركتل_فسيد_جيتفسجيد` | `pyprctl.fsid.getfsgid` |
| `بيبركتل_فسيد_جيتفسويد` | `pyprctl.fsid.getfsuid` |
| `بيبركتل_فسيد_سيتفسجيد` | `pyprctl.fsid.setfsgid` |
| `بيبركتل_فسيد_سيتفسويد` | `pyprctl.fsid.setfsuid` |
| `بيبركتل_في_بركتل` | `pyprctl.ffi.prctl` |
| `بيبركتل_في_بويلد_وسيرور` | `pyprctl.ffi.build_oserror` |
| `بيبركتل_في_سيس_سيتجراوبس` | `pyprctl.ffi.sys_setgroups` |
| `بيبركتل_في_سيس_سيتريسجيد` | `pyprctl.ffi.sys_setresgid` |
| `بيبركتل_في_سيس_سيتريسويد` | `pyprctl.ffi.sys_setresuid` |
| `بيبركتل_في_سيس_يكسيت` | `pyprctl.ffi.sys_exit` |
| `بيبركتل_كابس_جلب_سيكوريبيتس` | `pyprctl.caps.get_securebits` |
| `بيبركتل_كابس_سكوبيد_يفيكتيف_كابس` | `pyprctl.caps.scoped_effective_caps` |
| `بيبركتل_كابس_سيكبيتس` | `pyprctl.caps.Secbits` |
| `بيبركتل_كابس_ضبط_سيكوريبيتس` | `pyprctl.caps.set_securebits` |
| `بيبركتل_كابس_كاب` | `pyprctl.caps.Cap` |
| `بيبركتل_كابس_كاب_امبينت_امسح_كل` | `pyprctl.caps.cap_ambient_clear_all` |
| `بيبركتل_كابس_كاب_امبينت_بروب` | `pyprctl.caps.cap_ambient_probe` |
| `بيبركتل_كابس_كاب_امبينت_ريس` | `pyprctl.caps.cap_ambient_raise` |
| `بيبركتل_كابس_كاب_امبينت_سوبورتيد` | `pyprctl.caps.cap_ambient_supported` |
| `بيبركتل_كابس_كاب_امبينت_لوير` | `pyprctl.caps.cap_ambient_lower` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-pyprctl/issues) ومعاه الكود ورسالة الخطأ.
