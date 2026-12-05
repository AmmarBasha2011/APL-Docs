من scipy استورد stats, optimize
اطبع("متوسط:", stats.tmean([1, 2, 3, 4, 5]))
نتيجة = optimize.minimize_scalar(lambda س: (س - 3) ** 2)
اطبع("أصغر قيمة عند:", round(float(نتيجة.x), 3))
