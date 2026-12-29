Last updated: 2026-12-08

# مكتبة clusterscope

مكتبة clusterscope للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `clusterscope`.

حزمة Python: [`clusterscope`](https://pypi.org/project/clusterscope/). الرخصة: PSF-2.0. الريبو: [apl-clusterscope](https://github.com/AmmarBasha2011/apl-clusterscope).

## التثبيت

```
عمار مكتبة تحميل clusterscope
```

## الاستخدام

```apl
استورد clusterscope
```

## الكلمات اللي بتضيفها

**80 عنصراً عربياً** (الدوال: 77، الثوابت: 3).

| الكلمة | بتقابل |
|---|---|
| `كلوستيرسكوب_بارسير_بارس_ميموري_إلى_جب` | `clusterscope.parser.parse_memory_to_gb` |
| `كلوستيرسكوب_جوب_معلومات_جوب_معلومات` | `clusterscope.job_info.JobInfo` |
| `كلوستيرسكوب_جوب_معلومات_جوب_معلومات_جلب_جلوبال_رانك` | `clusterscope.job_info.JobInfo.get_global_rank` |
| `كلوستيرسكوب_جوب_معلومات_جوب_معلومات_جلب_جوب_اسم` | `clusterscope.job_info.JobInfo.get_job_name` |
| `كلوستيرسكوب_جوب_معلومات_جوب_معلومات_جلب_جوب_يد` | `clusterscope.job_info.JobInfo.get_job_id` |
| `كلوستيرسكوب_جوب_معلومات_جوب_معلومات_جلب_لوكال_رانك` | `clusterscope.job_info.JobInfo.get_local_rank` |
| `كلوستيرسكوب_جوب_معلومات_جوب_معلومات_جلب_ماستير_ادر` | `clusterscope.job_info.JobInfo.get_master_addr` |
| `كلوستيرسكوب_جوب_معلومات_جوب_معلومات_جلب_ماستير_بورت` | `clusterscope.job_info.JobInfo.get_master_port` |
| `كلوستيرسكوب_جوب_معلومات_جوب_معلومات_جلب_هل_رانك_زيرو` | `clusterscope.job_info.JobInfo.get_is_rank_zero` |
| `كلوستيرسكوب_جوب_معلومات_جوب_معلومات_جلب_ورلد_حجم` | `clusterscope.job_info.JobInfo.get_world_size` |
| `كلوستيرسكوب_جوب_معلومات_جوب_معلومات_ضبط_تورتش_ديستريبوتيد_ينف_فروم_سلورم` | `clusterscope.job_info.JobInfo.set_torch_distributed_env_from_slurm` |
| `كلوستيرسكوب_ذاكرة_مؤقتة_حمّل` | `clusterscope.cache.load` |
| `كلوستيرسكوب_ذاكرة_مؤقتة_ساف` | `clusterscope.cache.save` |
| `كلوستيرسكوب_ذاكرة_مؤقتة_فس_ذاكرة_مؤقتة` | `clusterscope.cache.fs_cache` |
| `كلوستيرسكوب_شيل_شغّل_كلي` | `clusterscope.shell.run_cli` |
| `كلوستيرسكوب_فاليدات_جوب_جين_تاسك_سلورم_فاليداتور` | `clusterscope.validate.job_gen_task_slurm_validator` |
| `كلوستيرسكوب_فاليدات_فاليدات_قسّم_يكسيستس` | `clusterscope.validate.validate_partition_exists` |
| `كلوستيرسكوب_كلوستير_معلومات_AWS_كلوستير_معلومات` | `clusterscope.cluster_info.AWSClusterInfo` |
| `كلوستيرسكوب_كلوستير_معلومات_AWS_كلوستير_معلومات_جلب_اوس_نكل_سيتينجس` | `clusterscope.cluster_info.AWSClusterInfo.get_aws_nccl_settings` |
| `كلوستيرسكوب_كلوستير_معلومات_AWS_كلوستير_معلومات_هل_اوس_كلوستير` | `clusterscope.cluster_info.AWSClusterInfo.is_aws_cluster` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-clusterscope/issues) ومعاه الكود ورسالة الخطأ.
