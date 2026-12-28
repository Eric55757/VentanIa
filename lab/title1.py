from pathlib import Path
import struct as s
p=Path('outputs/VentanIa-1.0.0/VentanIa Launcher.exe')
b=bytearray(p.read_bytes())
h=s.unpack_from('<I',b,60)[0]+264+40
assert b[h:h+6]==b'.rdata'
l=s.unpack_from('<I',b,h+8)[0];i=0xd89a00+l
assert b[i:i+8]==bytes(8)
b[i:i+8]=b'VentanIa'
s.pack_into('<I',b,h+8,l+8)
j=0x42e183-6
assert b[j:j+10]==bytes.fromhex('c6 40 04 41 c7 00 56 4f 44 4b')
b[j:j+10]=bytes.fromhex('48 8b 0d')+s.pack('<i',i+0xa00-j-7)+bytes.fromhex('48 89 08')
for k in [0x42e183-29,0x42e2a6,0x42e2b8]:
 assert b[k]==5,(hex(k),b[k])
 b[k]=8
p.write_bytes(b)
