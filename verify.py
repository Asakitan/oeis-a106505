from math import gcd
bound=512
# s^2-r^2 >= 2*r+1. This bound is exhaustive for the requested window.
seen={s*s-r*r for r in range(1,(bound-1)//2+1) for s in range(r+1,2*r)
      if gcd(r,s)==1 and s*s-r*r<=bound}
want={c for c in range(1,bound+1) if (c>=5 and c%2) or (c>=16 and c%8==0)}
assert seen==want
a=[0]+sorted(seen)
assert all(a[i+5]==a[i]+8 for i in range(3,len(a)-5))
p=[0,5,2,2,2,2,-3,-1,-1]
for i in range(len(a)):
    val=sum(c*a[i-j] for j,c in [(0,1),(1,-1),(5,-1),(6,1)] if i>=j)
    assert val==(p[i] if i<len(p) else 0)
print("Exhaustive through common side 512;",len(seen),"distinct values; rational series verified.")
