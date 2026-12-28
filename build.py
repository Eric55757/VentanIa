import struct as s,re,pathlib
import sys, hashlib, subprocess
from icon_resource import embed_icon
if not __debug__: raise SystemExit("Ative as verificações do Python.")
if len(sys.argv)!=2: raise SystemExit("Uso: python build.py PASTA_DOS_ORIGINAIS")
inputs=pathlib.Path(sys.argv[1]).resolve()
out=pathlib.Path("dist")
expected={"vodka-launcher":"8494B6703596CBD0FC3E9E8FF5F7E90700C17421B4F497BA488239847042328A",
          "vodka":"286FD48DE30C2EE1638CFD88CF37002E3E44A0B69317090CFB2F46845283426D"}
for n,h in expected.items():
 if hashlib.sha256((inputs/(n+".exe")).read_bytes()).hexdigest().upper()!=h:
  raise SystemExit("Original incompatível: "+n)
if out.resolve()==inputs: raise SystemExit("Use outra pasta de entrada.")
def run(*args): subprocess.run(args,check=True)
out.mkdir(exist_ok=True)
run("pwsh", "-NoProfile", "-STA", "-File", "icon.ps1")
run("node","launcher.cjs",str(inputs/"vodka-launcher.exe"))
run("as","intro.s","-o","dist/intro.o")
symbols=dict(rendered=0x532cfe4,loglevel=0x29ca690,read_option=0x12781c0,live=0x11ab1d0,current=0x532315c,target=0x532cfe0,deadline=0x532cfe8)
run("ld","-Ttext","0x53cf200","--image-base","0",*[f"--defsym={k}={v:#x}" for k,v in symbols.items()],"-e","0x53cf200","dist/intro.o","-o","dist/intro.tmp")
run("objcopy","-j",".text","-O","binary","dist/intro.tmp","dist/intro.bin")
out.mkdir(exist_ok=True)
for name in ['vodka-launcher','vodka']:
 b=bytearray((inputs/(name+'.exe')).read_bytes())
 def u(p):return s.unpack_from('<I',b,p)[0]
 def put(p,x):s.pack_into('<I',b,p,x)
 pe=u(60)
 sections={bytes(b[i:i+8]).rstrip(b'\0'):i for i in range(pe+264,pe+264+40*s.unpack_from('<H',b,pe+6)[0],40)}
 r=sections[b'.rdata']; g=sections[b'.reloc']
 base=0x140000000+u(r+12)-u(r+20)
 if name=='vodka-launcher':
  c=open('dist/ui.br','rb').read()
  assert len(c)<122601 and u(0xf12b40)==122601
  b[0xe9869b:0xe9869b+122601]=c.ljust(122601,b'\0')
  put(0xf12b40,len(c))
 tables=[m.start()+132 for m in re.finditer(b'frame_rateFrame-rate cap',b)]

 va=u(pe+80)
 blob=bytearray(512)
 rates=[20,30,40,60,120,10,12,15]
 pivot=384
 for j,x in enumerate(rates*2):
  label=(('intro' if j>=8 else '')+str(x)).encode()
  blob[pivot:pivot+len(label)]=label
  s.pack_into('<QQd',blob,j*24,0x140000000+va+pivot,len(label),30+x/1024 if j>=8 else x)
  pivot+=len(label)
 for t in tables:
  key=s.pack('<QQ',base+t,5)
  assert b.count(key)==1
  p=b.index(key)
  b[p:p+16]=s.pack('<QQ',0x140000000+va,16)
 rel=u(g+20); size=u(pe+180)
 assert size==u(g+8) and rel+u(g+16)==len(b)
 blocks={};i=rel
 while i<rel+size:
  page,l=u(i),u(i+4)
  assert l>=8
  blocks.setdefault(page,[]).extend(x[0] for x in s.iter_unpack('<H',b[i+8:i+l]) if x[0])
  i+=l
 for j in range(16):
  addr=va+24*j
  blocks.setdefault(addr&~4095,[]).append(0xa000|(addr&4095))
 data=bytearray()
 for page,items in sorted(blocks.items()):
  if len(items)%2:items.append(0)
  data+=s.pack('<II'+'H'*len(items),page,8+len(items)*2,*items)
 raw=(len(data)+511)&~511
 assert u(g+12)+raw<=u(pe+80)
 put(pe+32,u(pe+32)+raw-u(g+16))
 put(g+16,raw);put(g+8,len(data));put(pe+180,len(data))
 b[rel:]=data.ljust(raw,b'\0')

 game=name=='vodka'
 if game:
  assert va==0x53cf000
  code=open('dist/intro.bin','rb').read()
  assert len(code)<=512
  blob+=code.ljust(512,bytes(1))
  d=sections[b'.data']
  assert u(d+12)+u(d+8)<0x532cfe0
  put(d+8,0x532cff0-u(d+12))
  for addr,dest,old in [(0x120e0db,va+768,"488b05aec57b01"),(0x12efcbd,va+512,'e8fe84f8ff'),(0x12efcf3,va+512,'e8c884f8ff'),(0x671b4b,va+640,'41bd01000000')]:
   q=addr-3072
   assert b[q:q+len(old)//2].hex()==old
   b[q:q+len(old)//2]=bytes([232])+s.pack('<i',dest-addr-5)+bytes([144])*(len(old)//2-5)
 h=pe+264+len(sections)*40
 assert not any(b[h:h+40])
 s.pack_into('<8sIIIIIIII',b,h,b'.intro',len(blob),va,len(blob),len(b),0,0,0,0x60000020 if game else 0x40000040)
 s.pack_into('<H',b,pe+6,len(sections)+1)
 put(pe+80,va+4096)
 put(pe+32,u(pe+32)+512)
 if game:put(pe+28,u(pe+28)+512)
 b+=blob
 print(name,len(b))

 if game:
  assert b[0x11ba07f-3072]==50
  b[0x11ba07f-3072]=52
 else:
  embed_icon(b,out)
  k=bytes.fromhex("bd04effe00000100"+"0900000000000200"*2)
  assert b.count(k)==1
  b=b.replace(k,k.replace(bytes.fromhex("00000200"),bytes.fromhex("00000400")))
  b=b.replace("0.9.2".encode("utf-16le"),"0.9.4".encode("utf-16le"))
 b=b.replace(b"0.9.2",b"0.9.4")
 (out/("vodka.exe" if game else "VentanIa.exe")).write_bytes(b)
