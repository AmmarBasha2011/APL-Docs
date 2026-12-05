استورد pytz
استورد datetime
توقيت = بيتي_زد_تيميزون("Africa/Cairo")
لحظة = توقيت.localize(datetime.datetime(2026, 7, 1, 12, 0))
اطبع("القاهرة في الصيف:", لحظة.isoformat())
اطبع("الفرق عن UTC:", لحظة.utcoffset())
طوكيو = لحظة.astimezone(بيتي_زد_تيميزون("Asia/Tokyo"))
اطبع("نفس اللحظة في طوكيو:", طوكيو.isoformat())
