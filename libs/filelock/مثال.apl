استورد filelock, os, tempfile
مسار = os.path.join(tempfile.gettempdir(), "apl_demo.lock")
قفل = filelock.FileLock(مسار)
مع قفل مثل _:
    اطبع("القفل مقفول؟", قفل.is_locked)
اطبع("بعد الخروج؟", قفل.is_locked)
