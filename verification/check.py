"""Exact checks of the projection recursion and drift; not a proof of convergence."""
from fractions import Fraction as F
from math import comb, factorial, prod
from itertools import product

checks = 0
for d in range(2,8):
    r=d-1
    for k in range(2,18):
        for y in range(25):
            P=[F(comb(y,z),k**y)*(k-1)**(y-z) for z in range(y+1)]
            assert sum(P)==1
            E=sum(p*(y-z+d*(z>0)) for z,p in enumerate(P))
            R=lambda u: prod(range(u+1,u+r+1))
            D=R(k)*y-R(k-1)*E
            assert D==d*R(k-1)*(F(y,k)-1+F(k-1,k)**y)
            assert 0<=D<=F(d*R(k-1)*comb(y,2),k*k)
            checks+=1
# For d=2, compare the law's mean coefficient in units of pi^(3/2).
sqrt_gamma_ratio_half = lambda m: F(factorial(2*m),4**m*factorial(m)*factorial(m-1))
assert (2*sqrt_gamma_ratio_half(2)-sqrt_gamma_ratio_half(4))/2 == F(13,64)
# Check inclusion-exclusion on every ordered-arrow d=2 DAG through order 6.
dags=0
for heads in product(*(list(product(range(k), repeat=2)) for k in range(1,6))):
    reach=[1]
    for j,(a,b) in enumerate(heads,1):
        reach.append((1<<j)|reach[a]|reach[b])
    A,B=reach[-2:]
    assert A.bit_count()+B.bit_count()-(A|B).bit_count()==(A&B).bit_count()
    dags+=1
print(f"{checks} exact drift instances and {dags} finite graphs checked; d=2 mean matches.")
