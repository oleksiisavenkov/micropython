# Writing to a BytesIO after a very large seek must raise, not crash.

try:
    import io

    io.BytesIO
except (ImportError, AttributeError):
    print("SKIP")
    raise SystemExit

try:
    b = io.BytesIO()
    b.seek(1 << 62)
    b.write(b"a")
except (MemoryError, OverflowError):
    print("error")
