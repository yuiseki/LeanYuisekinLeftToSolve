import numpy as np, math, sys
TWO_PI=2*math.pi
G=1200
t=np.linspace(0,TWO_PI,G+1)
T1,T2=np.meshgrid(t,t,indexing='ij')
T3=TWO_PI-T1-T2
mask=T3>=-1e-12
T1,T2,T3=T1[mask],T2[mask],np.clip(T3[mask],0,None)
def f(q,x): return 2*np.arctan(q*np.sin(x)/(1+q*np.cos(x)))
def envelope(q):
    A=f(q,T1)+f(q,T2)+f(q,T3)
    beta=lambda x:(f(q,x)+math.pi-x)/2
    al=beta(T1)+beta(T2)
    # bin by alpha, take max, then upper concave hull
    bins=np.linspace(0,math.pi,1501)
    idx=np.clip(np.digitize(al,bins)-1,0,1499)
    mx=np.full(1500,-np.inf); np.maximum.at(mx,idx,A)
    # representative alpha: use upper edge of bin (conservative for decreasing? use exact points instead)
    amax=np.full(1500,np.nan); 
    order=np.argsort(-A); 
    xs=[];ys=[]
    for b in range(1500):
        if np.isfinite(mx[b]): xs.append(bins[b+1]); ys.append(mx[b])  # alpha upper edge: envelope shifted right => conservative upper hull? 
    xs=np.array(xs);ys=np.array(ys)
    # upper hull
    H=[]
    for p in zip(xs,ys):
        while len(H)>=2 and (H[-1][0]-H[-2][0])*(p[1]-H[-2][1])-(H[-1][1]-H[-2][1])*(p[0]-H[-2][0])>=0: H.pop()
        H.append(p)
    H=np.array(H)
    return lambda a: np.interp(a,H[:,0],H[:,1])
def ok(N,q):
    k=math.floor(6-12/N); S=6*N-12
    nk1=S-k*N; nk=N-nk1
    env=envelope(q)
    h=lambda d: d*env(TWO_PI/d)
    return nk*h(k)+nk1*h(k+1) < 4*math.pi*3 , nk*h(k)+nk1*h(k+1)
def ceiling(N):
    lo,hi=0.01,0.3
    for _ in range(30):
        mid=(lo+hi)/2
        if ok(N,mid)[0]: lo=mid
        else: hi=mid
    return lo
def deg(q): return math.degrees(math.acos((1-q)/(1+q)))
def ft(N):
    w=N*math.pi/(6*N-12); return math.degrees(math.acos(1/math.tan(w)/math.sqrt(3)))
for N in [int(x) for x in sys.argv[1:]]:
    q=ceiling(N); print(N, round(ft(N),4), round(q,5), round(deg(q),4), round(deg(q)-ft(N),4), flush=True)
