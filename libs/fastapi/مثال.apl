من fastapi.testclient استورد TestClient
تطبيق = فاست_أبي()
@تطبيق.get("/سلام")
دالة سلام():
    ارجع {"رسالة": "أهلاً"}
اطبع(TestClient(تطبيق).get("/%D8%B3%D9%84%D8%A7%D9%85").json())
