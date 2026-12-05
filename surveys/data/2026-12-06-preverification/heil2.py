from fractions import Fraction as F
import math
def bound(n, ears):
    best=None;arg=None
    for h in range(3,n+1):
        v=min([F(1,2*n-h-2)]+[e(h) for e in ears])
        if best is None or v>best: best,arg=v,h
    return best,arg
sq_old=[lambda h:F(8,h*h)]
tr_old=[lambda h:F(9,h*h)]
sq_new=sq_old+[lambda h:F(32,h**3)]
tr_new=tr_old+[lambda h:F(27,h**3)]
# GL: (4/h) sin^2(pi/h) (float, for comparison only)
gl=lambda h:4/h*math.sin(math.pi/h)**2
sinsq=lambda h:8*math.sin(2*math.pi/h)/h**2
sintr=lambda h:18/math.sqrt(3)*math.sin(2*math.pi/h)/h**2
def fbound(n,ears):
    return max(min([1/(2*n-h-2)]+[e(h) for e in ears]) for h in range(3,n+1))
cur_sq={9:F(1,8)}; cur_tr={}
print("family\tn\tcurrent\tnew_exact\thull_h\tgain_pct\tsine_route\tGL_route")
cnt=0
for fam,old,new,sinr,C in [('heilbronn-square',sq_old,sq_new,sinsq,8),('heilbronn-triangle',tr_old,tr_new,sintr,9)]:
    for n in range(9,37):
        o,_=bound(n,old)
        if fam=='heilbronn-square' and n==9: o=F(1,8)
        nw,h=bound(n,new)
        s=fbound(n,[lambda h,C=C:C/h**2,sinr]); g=fbound(n,[lambda h,C=C:C/h**2,gl])
        cnt+= nw<o
        print(f"{fam}\t{n}\t{o}\t{nw}\t{h}\t{100*(1-float(nw/o)):.1f}\t1/{1/s:.2f}\t1/{1/g:.2f}")
print("improved:",cnt)
