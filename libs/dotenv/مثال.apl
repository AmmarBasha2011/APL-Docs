استورد dotenv, io
قيم = dotenv.dotenv_values(stream=io.StringIO("الاسم=APL\nالمنفذ=8080"))
اطبع(dict(قيم))
