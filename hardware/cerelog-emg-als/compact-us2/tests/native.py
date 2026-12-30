"""Build the exact .ino with test doubles for GPIO, SPI, serial, and time."""
from pathlib import Path
import sys,os,subprocess,json,shutil
D=Path(__file__).resolve().parents[1]
CC=Path(shutil.which(os.environ.get('CXX','g++')) or 'g++').resolve()
def main():
    gen=D/'offline'
    gen.mkdir(exist_ok=True)
    if not CC.is_file(): raise FileNotFoundError(CC)
    env={**os.environ,'PATH':str(CC.parent)+os.pathsep+os.environ['PATH'],'TMP':str(gen),'TEMP':str(gen)}
    exe=gen/'native.exe'
    cc=[str(CC),'-std=c++17','-O2','-Wall','-Wextra','-Wpedantic','-Werror',*(['-static'] if os.name=='nt' else []),'-Itests/stubs','tests/actual.cpp','-o',str(exe)]
    subprocess.run(cc,check=True,cwd=D,env=env)
    reports=[]
    cases='guards clean wrap long day boundary pending skip race late status badpost stall write stop noirq'.split()
    if len(sys.argv)>1:
        import hashlib
        data=Path(sys.argv[1]).resolve()
        if hashlib.sha256(data.read_bytes()).hexdigest()!='d2aed9fefa63ff4fa4bcb480791774373aba74afcbd0b460c20a6a74599fc71a':
            raise ValueError('C4 fixture mismatch')
        cases.append('replay')
    for case in cases:
        log=subprocess.check_output([str(exe),case,str(gen/case)]+([str(data)] if case=="replay" else []),text=True,env=env,cwd=D,timeout=60).strip()
        reports.append(log)
        print(log,flush=True)
    (gen/'native_results.json').write_text(json.dumps(dict(compiler=subprocess.check_output([str(CC),'--version'],env=env,text=True).splitlines()[0],scenarios=reports),indent=2))
if __name__=='__main__': main()

