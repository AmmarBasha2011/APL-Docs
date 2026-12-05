من bs4 استورد BeautifulSoup
حساء = BeautifulSoup("<html><body><h1>أهلاً</h1><a href='/x'>رابط</a></body></html>", "html.parser")
اطبع(حساء.h1.text)
اطبع(حساء.a["href"])
