Last updated: 2026-12-05

# مكتبة networkx

رسوم بيانية (شبكات) وأقصر طريق بين عقدتين.

التصنيف: بيانات. حزمة Python: [`networkx`](https://pypi.org/project/networkx/). الريبو: [apl-networkx](https://github.com/AmmarBasha2011/apl-networkx).

## التثبيت

```
عمار مكتبة تحميل networkx
```

## مثال كامل

المثال ده اتشغّل فعلاً، والنتيجة تحته هي اللي طلعت (2026-12-05).

```
استورد networkx
ج = networkx.Graph()
ج.add_edges_from([("أ", "ب"), ("ب", "ج"), ("ج", "د")])
اطبع("أقصر طريق:", networkx.shortest_path(ج, "أ", "د"))
اطبع("عدد العقد:", ج.number_of_nodes())
```

## النتيجة

```
أقصر طريق: ['أ', 'ب', 'ج', 'د']
 عدد العقد: 4
```

## كلمات من المكتبة

| الكلمة | بتقابل |
|---|---|
| `نتووركس_استثناء_يملك_A_دورة` | `networkx.exception.HasACycle` |
| `نتووركس_كسول_يمبورتس_اتاتش` | `networkx.lazy_imports.attach` |
| `نتووركس_كونفيرت_إلى_يدجيليست` | `networkx.convert.to_edgelist` |
| `نتووركس_ريلابيل_ريلابيل_نوديس` | `networkx.relabel.relabel_nodes` |
| `نتووركس_كونفيرت_فروم_يدجيليست` | `networkx.convert.from_edgelist` |
| `نتووركس_استثناء_نود_نوت_فاوند` | `networkx.exception.NodeNotFound` |
| `نتووركس_استثناء_نيتورك_X_خطأ` | `networkx.exception.NetworkXError` |
| `نتووركس_وتيلس_ميسك_جراوبس` | `networkx.utils.misc.groups` |
| `نتووركس_وتيلس_ميسك_سطّح` | `networkx.utils.misc.flatten` |
| `نتووركس_ريدوريت_جمل_توكين` | `networkx.readwrite.gml.Token` |

الجدول الكامل في README ريبو المكتبة.

## لو لقيت مشكلة

افتح Issue في [الريبو](https://github.com/AmmarBasha2011/apl-networkx/issues) ومعاه الكود ورسالة الخطأ.
