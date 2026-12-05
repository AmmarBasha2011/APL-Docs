استورد pendulum
د = بندولم_تاريخ_ووقت(2026, 12, 5, 12, 0, tz="Africa/Cairo")
اطبع(د.to_date_string())
اطبع("بعد 3 أيام:", د.add(days=3).to_date_string())
اطبع("اسم اليوم:", د.format("dddd"))
