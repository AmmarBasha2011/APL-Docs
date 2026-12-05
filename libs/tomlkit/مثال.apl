استورد tomlkit
وثيقة = tomlkit.parse('name = "APL"  # تعليق\nversion = 3')
وثيقة["version"] = 4
اطبع(tomlkit.dumps(وثيقة))
