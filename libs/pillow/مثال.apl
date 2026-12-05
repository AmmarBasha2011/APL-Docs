من PIL استورد Image
صورة = Image.new("RGB", (4, 2), "red")
اطبع(صورة.size, صورة.getpixel((0, 0)))
