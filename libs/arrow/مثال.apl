استورد arrow
وقت = وقت_من_قيمة("2026-12-05T20:00:00+02:00")
اطبع("التاريخ:", وقت.format("YYYY-MM-DD"))
اطبع("بعد أسبوع:", وقت.shift(weeks=1).format("YYYY-MM-DD"))
اطبع("بتوقيت UTC:", وقت.to("UTC").format("HH:mm"))
