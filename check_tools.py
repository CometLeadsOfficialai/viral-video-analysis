import shutil, importlib, sys
need_bin = ["ffmpeg", "yt-dlp"]
need_mod = ["PIL", "faster_whisper"]
ok = True
for b in need_bin:
    found = shutil.which(b)
    print(("OK   " if found else "MISSING ") + b)
    ok &= bool(found)
for m in need_mod:
    try:
        importlib.import_module(m); print("OK   " + m)
    except ImportError:
        print("MISSING " + m); ok = False
sys.exit(0 if ok else 1)
