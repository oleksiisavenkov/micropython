# Data written while another task is draining the stream must not be lost.

try:
    import asyncio, io
except ImportError:
    print("SKIP")
    raise SystemExit

try:
    io.IOBase
    asyncio.StreamWriter
except AttributeError:
    print("SKIP")
    raise SystemExit


class SlowStream(io.IOBase):
    def __init__(self):
        self.data = b""
        self.ready = False

    def write(self, buf):
        if not self.ready:
            return 0
        self.data += bytes(buf[:4])
        return len(buf[:4])

    def ioctl(self, req, arg):
        if req == 3:  # MP_STREAM_POLL
            return arg if self.ready else 0
        return 0


async def main():
    s = SlowStream()
    writer = asyncio.StreamWriter(s, {})
    writer.write(b"first-")
    task = asyncio.create_task(writer.drain())
    await asyncio.sleep_ms(10)
    writer.write(b"second")
    s.ready = True
    await task
    print(s.data)


asyncio.run(main())
