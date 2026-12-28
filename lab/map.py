from pathlib import Path
import subprocess as sp,struct,hashlib
w=Path('work')
out=Path('outputs/VentanIa-Lab')
out.mkdir(exist_ok=True)
def run(*cmd):sp.run(cmd,check=True,cwd=w)
run('gcc','testlab.c','test94lab.s','-o','testlab.exe')
run(str((w/'testlab.exe').resolve()))
syms=dict(rendered=0x532cfe4,loglevel=0x29ca690,read_option=0x12781c0,live=0x11ab1d0,current=0x532315c,target=0x532cfe0,deadline=0x532cfe8,until=0x532cfd0,saved=0x532cfd8,maplabel=0x1e89adc)
run('as','menulab.s','-o','menulab.o')
run('ld','-Ttext','0x53cf200','--image-base','0',*[f'--defsym={k}={v:#x}' for k,v in syms.items()],'-e','0x53cf200','menulab.o','-o','menulab.tmp')
run('objcopy','-j','.text','-O','binary','menulab.tmp','menulab.bin')
m=(w/'menulab.bin').read_bytes()
assert len(m)==512 and hashlib.sha256(m).hexdigest()=='1fc13bc21d60f5c059291abc96042d8ada6d499aebda5f80c5e0bd00e3566d4d'
b=bytearray(Path('outputs/VentanIa-1.0.0/ventania.exe').read_bytes())
assert hashlib.sha256(b).hexdigest()=='9322c18259412a3af50035328d962accccc38b5c53b3c6c0c010e70ec9c579ea'
i=0x2930d2-3072
assert b[i:i+9].hex()=='4883c4285b5d5f5ec3'
b[i:i+9]=bytes([233])+struct.pack('<i',0x53cf3a0-0x2930d7)+bytes([144])*4
b[-512:]=m
(out/'ventania.exe').write_bytes(b)
