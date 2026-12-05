استورد pyparsing
رقم = pyparsing.Word(pyparsing.nums)
جملة = رقم + "+" + رقم
نتيجة = جملة.parse_string("12 + 30")
اطبع(int(نتيجة[0]) + int(نتيجة[2]))
