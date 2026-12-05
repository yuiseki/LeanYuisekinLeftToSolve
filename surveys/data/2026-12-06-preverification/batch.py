import subprocess, math, sys, json
sys.path.insert(0,'.')
from design import design
import os
G=os.environ.get('GEN_ENVELOPE_CERT','gen_envelope_cert.py')  # LeanSphericalCovering/scripts/research/gen_envelope_cert.py
ceil={}
for line in open('ceilings.txt'):
    N,ft,q,d,g=line.split(); ceil[int(N)]=(float(ft),float(d))
out=[]
for N in range(19,31):
    ft,cd=ceil[N]
    D=math.floor((cd-0.01)*100)/100
    r=design(N,D)
    gen=[]
    for a,b,tag in ((r['a1'],r['b1'],'L1'),(r['a2'],r['b2'],'L2')):
        p=subprocess.run(['python3','-I',G,'--name',f'cert{N}_{tag}','--qmax',str(r['qMax']),f'--a={a}',f'--b={b}'],capture_output=True,text=True)
        ok=p.returncode==0
        if ok: open(f'cert{N}_{tag}.lean','w').write(p.stdout)
        gen.append((tag,ok,len(p.stdout)))
    rec=dict(N=N,fejes_toth=ft,ceiling=cd,target=D,gain=round(D-ft,4),qMax=str(r['qMax']),L1=f"a={r['a1']} b={r['b1']}",L2=f"a={r['a2']} b={r['b2']}",secant_ok=r['secant_ok'],margin=round(r['margin'],5),generator=gen)
    print(json.dumps(rec),flush=True); out.append(rec)
json.dump(out,open('r3_results.json','w'),indent=1)
