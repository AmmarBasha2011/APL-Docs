من cryptography.fernet استورد Fernet
مفتاح = Fernet.generate_key()
مشفّر = Fernet(مفتاح).encrypt("سر مهم".encode("utf-8"))
اطبع("النص المشفّر مختلف:", مشفّر != "سر مهم".encode("utf-8"))
اطبع("بعد فك التشفير:", Fernet(مفتاح).decrypt(مشفّر).decode("utf-8"))
