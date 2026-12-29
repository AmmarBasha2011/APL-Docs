Last updated: 2026-12-08

# مكتبة executor

مكتبة executor للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `executor`.

حزمة Python: [`executor`](https://pypi.org/project/executor/). الرخصة: PSF-2.0. الريبو: [apl-executor](https://github.com/AmmarBasha2011/apl-executor).

## التثبيت

```
عمار مكتبة تحميل executor
```

## الاستخدام

```apl
استورد executor
```

## الكلمات اللي بتضيفها

**140 عنصراً عربياً** (الدوال: 115، الثوابت: 25).

| الكلمة | بتقابل |
|---|---|
| `يكسيكوتور_بروسيس_بروسيس_تيرميناتيون_فيليد` | `executor.process.ProcessTerminationFailed` |
| `يكسيكوتور_بروسيس_كونترولابل_بروسيس` | `executor.process.ControllableProcess` |
| `يكسيكوتور_بروسيس_كونترولابل_بروسيس_انتظار_فور_بروسيس` | `executor.process.ControllableProcess.wait_for_process` |
| `يكسيكوتور_بروسيس_كونترولابل_بروسيس_تيرمينات` | `executor.process.ControllableProcess.terminate` |
| `يكسيكوتور_بروسيس_كونترولابل_بروسيس_تيرمينات_هيلبير` | `executor.process.ControllableProcess.terminate_helper` |
| `يكسيكوتور_بروسيس_كونترولابل_بروسيس_كيل` | `executor.process.ControllableProcess.kill` |
| `يكسيكوتور_بروسيس_كونترولابل_بروسيس_كيل_هيلبير` | `executor.process.ControllableProcess.kill_helper` |
| `يكسيكوتور_تشروت_تشانج_روت_كوماند` | `executor.chroot.ChangeRootCommand` |
| `يكسيكوتور_تكب_انتظار_ونتيل_كونيكتيد` | `executor.tcp.WaitUntilConnected` |
| `يكسيكوتور_تكب_انتظار_ونتيل_كونيكتيد_انتظار_ونتيل_كونيكتيد` | `executor.tcp.WaitUntilConnected.wait_until_connected` |
| `يكسيكوتور_تكب_مهلة_خطأ` | `executor.tcp.TimeoutError` |
| `يكسيكوتور_تكب_يفيميرال_TCP_سيرفير` | `executor.tcp.EphemeralTCPServer` |
| `يكسيكوتور_تكب_يفيميرال_TCP_سيرفير_بدء` | `executor.tcp.EphemeralTCPServer.start` |
| `يكسيكوتور_تكب_يفيميرال_بورت_الوكاتور` | `executor.tcp.EphemeralPortAllocator` |
| `يكسيكوتور_جلب_سيرتش_مسار` | `executor.get_search_path` |
| `يكسيكوتور_جلب_مسار_يكستينسيونس` | `executor.get_path_extensions` |
| `يكسيكوتور_ستشروت_سيكور_تشانج_روت_كوماند` | `executor.schroot.SecureChangeRootCommand` |
| `يكسيكوتور_سش_سيرفير_SSH_سيرفير` | `executor.ssh.server.SSHServer` |
| `يكسيكوتور_سش_سيرفير_SSH_سيرفير_بدء` | `executor.ssh.server.SSHServer.start` |
| `يكسيكوتور_سش_سيرفير_SSH_سيرفير_جينيرات_إعداد` | `executor.ssh.server.SSHServer.generate_config` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-executor/issues) ومعاه الكود ورسالة الخطأ.
