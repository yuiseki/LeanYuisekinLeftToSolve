# Exact mirror of LeapsInBounds.Folding.IsFolding; brute force small maps.
import itertools, math, sys
def cross(a,b,c,d):
    return (min(a,b)<min(c,d)<max(a,b)<max(c,d)) or (min(c,d)<min(a,b)<max(c,d)<max(a,b))
def creases(m,n):
    V=[((i,j),(i+1,j),i%2,'r') for i in range(m-1) for j in range(n)]
    H=[((i,j),(i,j+1),j%2,'c') for i in range(m) for j in range(n-1)]
    return V,H
def is_folding(m,n,lev):
    V,H=creases(m,n)
    for L in (V,H):
        for (a,b,p,_),(c,d,q,_) in itertools.combinations(L,2):
            if p==q and cross(lev[a],lev[b],lev[c],lev[d]): return False
    return True
def foldings(m,n):
    cells=[(i,j) for i in range(m) for j in range(n)]
    for perm in itertools.permutations(range(m*n)):
        lev=dict(zip(cells,perm))
        if is_folding(m,n,lev): yield lev
def restrict(lev,r0,c0,r,s):
    sub=[(i,j) for i in range(r0,r0+r) for j in range(c0,c0+s)]
    order=sorted(sub,key=lambda x:lev[x])
    return {(x[0]-r0,x[1]-c0):k for k,x in enumerate(order)}
res={}
for (m,n) in [(1,4),(1,5),(2,2),(2,3),(2,4),(3,3)]:
    F=list(foldings(m,n)); res[(m,n)]=len(F)
    bad=0
    for lev in F:
        for r in range(1,m+1):
          for s in range(1,n+1):
            for r0 in range(m-r+1):
              for c0 in range(n-s+1):
                if not is_folding(r,s,restrict(lev,r0,c0,r,s)): bad+=1
    print(m,n,'count',len(F),'restriction failures',bad,flush=True)
# block bound check: count(m,n) <= (mn)! prod c(B)/|B|!
c=lambda r,s: res.get((r,s)) or res.get((s,r)) or {(1,1):1,(1,2):2,(1,3):6}[(min(r,s),max(r,s))]
tests=[((2,4),[(2,2),(2,2)]),((3,3),[(1,3),(2,3)]),((2,4),[(1,4),(1,4)]),((3,3),[(3,1),(3,2)]),((2,3),[(2,2),(2,1)])]
for (m,n),bl in tests:
    ub=math.factorial(m*n)
    for (r,s) in bl: ub=ub*c(r,s)//math.factorial(r*s) if False else ub
    from fractions import Fraction
    ubf=Fraction(math.factorial(m*n))
    for (r,s) in bl: ubf*=Fraction(c(r,s),math.factorial(r*s))
    print((m,n),bl,'exact',res[(m,n)],'block bound',ubf, 'ok' if res[(m,n)]<=ubf else 'VIOLATION')
