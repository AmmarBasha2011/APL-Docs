Last updated: 2026-12-08

# مكتبة aiobreaker

مكتبة aiobreaker للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `aiobreaker`.

حزمة Python: [`aiobreaker`](https://pypi.org/project/aiobreaker/). الرخصة: PSF-2.0. الريبو: [apl-aiobreaker](https://github.com/AmmarBasha2011/apl-aiobreaker).

## التثبيت

```
عمار مكتبة تحميل aiobreaker
```

## الاستخدام

```apl
استورد aiobreaker
```

## الكلمات اللي بتضيفها

**49 عنصراً عربياً** (الدوال: 47، الثوابت: 2).

| الكلمة | بتقابل |
|---|---|
| `يوبريكير_حالة_سيركويت_افتح_حالة` | `aiobreaker.state.CircuitOpenState` |
| `يوبريكير_حالة_سيركويت_افتح_حالة_استدعاء` | `aiobreaker.state.CircuitOpenState.call` |
| `يوبريكير_حالة_سيركويت_افتح_حالة_استدعاء_اسينك` | `aiobreaker.state.CircuitOpenState.call_async` |
| `يوبريكير_حالة_سيركويت_افتح_حالة_قبل_استدعاء` | `aiobreaker.state.CircuitOpenState.before_call` |
| `يوبريكير_حالة_سيركويت_بريكير_أساس_حالة` | `aiobreaker.state.CircuitBreakerBaseState` |
| `يوبريكير_حالة_سيركويت_بريكير_أساس_حالة_استدعاء` | `aiobreaker.state.CircuitBreakerBaseState.call` |
| `يوبريكير_حالة_سيركويت_بريكير_أساس_حالة_استدعاء_اسينك` | `aiobreaker.state.CircuitBreakerBaseState.call_async` |
| `يوبريكير_حالة_سيركويت_بريكير_أساس_حالة_جينيراتور_استدعاء` | `aiobreaker.state.CircuitBreakerBaseState.generator_call` |
| `يوبريكير_حالة_سيركويت_بريكير_أساس_حالة_عند_سوكسيس` | `aiobreaker.state.CircuitBreakerBaseState.on_success` |
| `يوبريكير_حالة_سيركويت_بريكير_أساس_حالة_عند_فيلور` | `aiobreaker.state.CircuitBreakerBaseState.on_failure` |
| `يوبريكير_حالة_سيركويت_بريكير_أساس_حالة_قبل_استدعاء` | `aiobreaker.state.CircuitBreakerBaseState.before_call` |
| `يوبريكير_حالة_سيركويت_بريكير_حالة` | `aiobreaker.state.CircuitBreakerState` |
| `يوبريكير_حالة_سيركويت_بريكير_خطأ` | `aiobreaker.state.CircuitBreakerError` |
| `يوبريكير_حالة_سيركويت_بريكير_خطأ_نوم_ونتيل_افتح` | `aiobreaker.state.CircuitBreakerError.sleep_until_open` |
| `يوبريكير_حالة_سيركويت_كلوسيد_حالة` | `aiobreaker.state.CircuitClosedState` |
| `يوبريكير_حالة_سيركويت_كلوسيد_حالة_عند_فيلور` | `aiobreaker.state.CircuitClosedState.on_failure` |
| `يوبريكير_حالة_سيركويت_هالف_افتح_حالة` | `aiobreaker.state.CircuitHalfOpenState` |
| `يوبريكير_حالة_سيركويت_هالف_افتح_حالة_عند_سوكسيس` | `aiobreaker.state.CircuitHalfOpenState.on_success` |
| `يوبريكير_حالة_سيركويت_هالف_افتح_حالة_عند_فيلور` | `aiobreaker.state.CircuitHalfOpenState.on_failure` |
| `يوبريكير_ستوراج_أساس_سيركويت_بريكير_ستوراج` | `aiobreaker.storage.base.CircuitBreakerStorage` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-aiobreaker/issues) ومعاه الكود ورسالة الخطأ.
