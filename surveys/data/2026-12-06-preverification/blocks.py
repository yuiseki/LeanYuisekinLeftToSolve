import math, functools, csv, sys
U={(2,2):8,(2,3):60,(2,4):320,(2,5):1980,(2,6):10512,(2,7):60788,(2,8):320896,(3,3):1368,(3,4):15552,(3,5):201240,(4,4):300608,
   (1,1):1,(1,2):2,(1,3):6,(1,4):16,(1,5):50,(1,6):144,(1,7):462,(1,8):1392,(1,9):4536}
def u(r,s): return U.get((min(r,s),max(r,s)))
lg=lambda x: math.lgamma(x+1)/math.log(10)
@functools.lru_cache(None)
def best(r,s):
    # returns (gain_log10, list of blocks)
    cand=[]
    if u(r,s) is not None: cand.append((lg(r*s)-math.log10(u(r,s)), ((r,s),)))
    for a in range(1,r//2+1):
        g1,b1=best(a,s); g2,b2=best(r-a,s); cand.append((g1+g2,b1+b2))
    for a in range(1,s//2+1):
        g1,b1=best(r,a); g2,b2=best(r,s-a); cand.append((g1+g2,b1+b2))
    return max(cand)
targets=[(3,n) for n in range(16,19)]+[(4,n) for n in range(13,19)]+[(5,n) for n in range(11,19)]+[(6,n) for n in range(9,19)]+[(7,n) for n in range(8,19)]
w=csv.writer(sys.stdout,delimiter='\t')
w.writerow(['constant','current_upper','new_upper_exact_integer','log10_current','log10_new','blocks'])
for m,n in targets:
    g,bl=best(m,n)
    assert sum(r*s for r,s in bl)==m*n
    num=math.factorial(m*n); 
    for r,s in bl: num=num//math.factorial(r*s)   # multinomial, exact
    # check exactness of multinomial division
    chk=math.factorial(m*n)
    den=1
    for r,s in bl: den*=math.factorial(r*s)
    assert chk%den==0 and num==chk//den
    for r,s in bl: num*=u(r,s)
    from collections import Counter
    desc=' + '.join(f"{c}x({r}x{s})" for (r,s),c in sorted(Counter(tuple(sorted(b)) for b in bl).items()))
    w.writerow([f'map-folding-{m}-{n}',f'({m*n})!',num,round(lg(m*n),2),round(math.log10(num),2),desc])
