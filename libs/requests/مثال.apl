استورد requests
رد = جيت("https://example.com", timeout=20)
اطبع("كود الحالة:", رد.status_code)
اطبع("نوع المحتوى:", رد.headers["content-type"].split(";")[0])
اطبع("فيه Example Domain؟", "Example Domain" في رد.text)
