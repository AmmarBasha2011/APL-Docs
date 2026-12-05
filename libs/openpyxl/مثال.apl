استورد openpyxl, io
كتاب = openpyxl.Workbook()
ورقة = كتاب.active
ورقة.append(["الاسم", "الدرجة"])
ورقة.append(["أحمد", 90])
مخزن = io.BytesIO()
كتاب.save(مخزن)
مخزن.seek(0)
قيم = []
لكل سطر_خلايا في openpyxl.load_workbook(مخزن).active.iter_rows(values_only=True):
    قيم.append(list(سطر_خلايا))
اطبع(قيم)
