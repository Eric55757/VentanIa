"""Generate the Lab modifications from the two VentanIa 0.9.4 binaries."""
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

if not __debug__ or len(sys.argv)!=2:
    raise SystemExit("python lab/build_lab.py <VentanIa-0.9.4>")
src=Path(__file__).resolve().parent
base=Path(sys.argv[1]).resolve()
out=src.parent/"dist"/"Lab"
out.mkdir(parents=True,exist_ok=True)
def run(*args):
    subprocess.run(args, cwd=root, check=True)

with tempfile.TemporaryDirectory() as tmp:
    root=Path(tmp)
    shutil.copytree(src,root/"work")
    (root/"base").mkdir()
    for f in ["VentanIa Launcher.exe","vodka.exe"]:
        shutil.copyfile(base/f,root/"base"/f)
    (root/"outputs"/"VentanIa-1.0.0").mkdir(parents=True)
    run("node","work/v1.cjs")
    for stage in ["v1.py","title1.py","map.py"]:
        run(sys.executable,"work/"+stage)
    run("node","work/interface.cjs")
    run("node","--check","work/lab.mjs")
    compiler=Path(os.environ["WINDIR"])/"Microsoft.NET/Framework64/v4.0.30319/csc.exe"
    run(str(compiler),"/nologo","/platform:x64","/out:bridge.exe",str(root/"work/bridge.cs"))
    (out/"Adapters").mkdir(exist_ok=True)
    for pair in "aa ae an ea ee en na ne".split():
        shutil.copyfile(root/"bridge.exe",out/"Adapters"/("lab-"+pair+".exe"))
    shutil.copyfile(root/"outputs/VentanIa-Lab/ventania.exe",out/"ventania.exe")
    shutil.copyfile(root/"work/VentanIa Launcher.exe",out/"VentanIa Launcher.exe")
