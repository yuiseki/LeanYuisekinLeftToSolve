import numpy as np, math, sys
from fractions import Fraction as Fr
PI=math.pi
def f(q,x): return 2*np.arctan(q*np.sin(x)/(1+q*np.cos(x)))
t=np.linspace(0,2*PI,20001)
qs=None
def amax(qMax,b):
    best=-1e9
    for q in np.linspace(qMax*0.02,qMax,40):
        G=(2-b)*f(q,PI-t/2)+f(q,t)-(b/2)*t
        best=max(best,G.max())
    return best
def design(N,D):
    k=math.floor(6-12/N); S=6*N-12; nk1=S-k*N; nk=N-nk1
    c=math.cos(math.radians(D)); q=(1-c)/(1+c)
    qM=Fr(math.ceil(q*1e6),10**6)   # >= q(D)
    assert math.degrees(math.acos((1-float(qM))/(1+float(qM))))>=D
    bs=np.arange(-1.0,1.0,0.01)
    A=np.array([amax(float(qM),b) for b in bs])
    L1=(k+1)*A+2*PI*bs; L2=k*A+2*PI*bs
    b1=bs[L1.argmin()]; b2=bs[L2.argmin()]
    # rationalize: b to 1/100, a rounded up to 1/10000 with margin 2e-4
    def ra(b): return Fr(math.ceil((amax(float(qM),b)+2e-4)*1e4),10**4)
    B1=Fr(round(b1*100),100); B2=Fr(round(b2*100),100)
    A1=ra(float(B1)); A2=ra(float(B2))
    pi_hi=Fr(3141592654,10**9)
    # exact secant check with pi upper bound (b may be negative -> use interval)
    def val(a,b,d,pi): return a*d+2*pi*b
    best=None
    for pi in (Fr(3141592653,10**9),pi_hi):
        csec=val(A1,B1,k+1,pi)-val(A2,B2,k,pi)
        esec=(k+1)*val(A2,B2,k,pi)-k*val(A1,B1,k+1,pi)
        lhs=(6*N-12)*csec+N*esec
        okc = A1<=csec<=A2
        rhs=12*Fr(3141592653,10**9)
        best=(best or True) and (lhs<rhs) and okc
    return dict(N=N,D=D,k=k,qMax=qM,a1=A1,b1=B1,a2=A2,b2=B2,secant_ok=best,margin=float(rhs-lhs))
if __name__=='__main__':
    N=int(sys.argv[1]); D=float(sys.argv[2])
    print(design(N,D))
