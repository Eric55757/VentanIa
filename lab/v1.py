from pathlib import Path
import struct as s,hashlib
src=Path('base')
out=Path('outputs/VentanIa-1.0.0')
def u(i):return s.unpack_from('<I',b,i)[0]
def put(i,v):s.pack_into('<I',b,i,v)
def wide(t):return t.encode('utf-16le')
def add(t):
 i=raw+u(r+8)
 assert i+len(t)<=raw+u(r+16) and not any(b[i:i+len(t)])
 b[i:i+len(t)]=t
 put(r+8,u(r+8)+len(t))
 return i
def point(i,old,new):
 assert i+4+s.unpack_from('<i',b,i)[0]-delta==old,hex(i)
 put(i,new+delta-i-4)
def change(i,old,val):
 assert b[i]==old,(hex(i),b[i])
 b[i]=val
for g in (False,True):
 f=src/('vodka.exe' if g else 'VentanIa Launcher.exe')
 b=bytearray(f.read_bytes())
 assert hashlib.sha256(b).hexdigest().upper()==['A93B0587A3AEC9C428D93894AA0F255F72CC9E95F59D57FB4573173F4CD67CF2','D1FFDAF6791288FCE25F6E0AA6D1CFD88ACF6BEDBD32214DA8CC6BBD085657B4'][g]
 pe=u(60)
 secs={bytes(b[i:i+8]).rstrip(bytes(1)):i for i in range(pe+264,pe+264+40*s.unpack_from('<H',b,pe+6)[0],40)}
 r=secs[b'.rdata'];raw=u(r+20);delta=u(r+12)-raw-0xc00
 b=b.replace(b'0.9.4',b'1.0.1')
 if g:
  assert b[0x11b947f:0x11b9486]==b'4\xc7\x000.9.'
  b[0x11b947f:0x11b9486]=b'1\xc7\x001.0.'
  point(0x132581b,0x1bbaf0c,add(b'VentanIa'))
  change(0x132581b-14,5,8)
  point(0x1334970,0x1bbb760,add(b'\x09VentanIa \xc0\0'))
  point(0x8116b8,0x1a912f5,add(b'\x0c | VentanIa '+b[0x1a912ff:0x1a91311]))
  point(0xd42849,0x1aa0ef2,add(wide('VentanIa\0')))
 else:
  name=add(b'ventania.exe\0')
  for i,old,k in [(0x40cd36,0xdaaa18,7),(0x40d074,0xdaaa18,7),(0x40e274,0xdaaa18,17),(0x40e3a0,0xdaaa18,17),(0x40e4e5,0xdaaa18,11),(0x562dd3,0xdc83e6,7),(0x78761b,0xf4c16a,7)]:
   point(i,old,name);change(i-k,9,12)
  for i in (0x6e263f,0x6e266a):point(i,0xf323b7,name)
  change(0x6e26a7,9,12)
  for i,offsets,op,suffix in [(0x60dcc4,[-40,-28,17],b'\x48\x8b\x05',bytes.fromhex('49 89 06 41 c7 46 08')),(0x616e6b,[-25,18,30],b'\x48\x8b\x0d',bytes.fromhex('48 89 08 c7 40 08'))]:
   for off in offsets:change(i+off,9,12)
   code=op+s.pack('<i',name+delta-i-5)+suffix+b'.exe'
   assert b[i:i+8]==b'vodka.ex' and b[i+len(code)-3]==101
   b[i-2:i-2+len(code)]=code
  b=b.replace(wide('VODKA Launcher'),wide('VentanIa')+bytes(12))
  b=b.replace(wide('0.9.4'),wide('1.0.1'))
  v=b[0x148a650:0x148a814]
  v[48:64]=s.pack('<4I',65536,65536,65536,65536)
  for off in [0,0x5c,0x80]:
   print(hex(off),s.unpack_from('<H',v,off)[0])
   s.pack_into('<H',v,off,s.unpack_from('<H',v,off)[0]+16)
  for off in [0x148a714,0x148a774]:
   pos=off-0x148a650
   assert v[pos] in (52,44)
   v[pos]+=8;v[pos+2]=9
  v=v.replace(wide('VODKA\0'),wide('VentanIa\0')+bytes(2))
  assert len(v)==468
  h=secs[b'.intro'];size=u(h+8)
  put(0x148a630,u(h+12)+size);put(0x148a634,len(v))
  b.extend(v.ljust(512,bytes(1)))
  put(h+8,size+512);put(h+16,size+512);put(pe+32,u(pe+32)+512)
  assert u(h+12)+size+512<=u(pe+80)
  c=Path('work/v1.br').read_bytes()
  assert len(c)<122601
  b[0xe9869b:0xe9869b+122601]=c.ljust(122601,bytes(1));put(0xf12b40,len(c))
 (out/('ventania.exe' if g else f.name)).write_bytes(b)
