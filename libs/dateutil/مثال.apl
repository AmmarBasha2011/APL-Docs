من dateutil استورد parser, relativedelta
د = parser.parse("2026-12-05 20:00")
اطبع("بعد شهر:", (د + relativedelta.relativedelta(months=1)).date())
