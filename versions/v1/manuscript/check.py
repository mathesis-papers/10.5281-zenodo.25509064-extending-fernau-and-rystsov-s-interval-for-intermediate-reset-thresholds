from itertools import product
from collections import deque
from functools import lru_cache

@lru_cache(None)
def chain(row):
    Q=[None]+[(a,j) for a,n in enumerate(row) for j in range(1,n+1)]
    return tuple(tuple(i if not p or p[0]!=x else (i-1 if p[1]>1 else 0)
                       for i,p in enumerate(Q)) for x in range(len(row)))

@lru_cache(None)
def threshold(rows):
    factors=list(map(chain,rows))
    start=tuple(frozenset(range(len(A[0]))) for A in factors)
    todo=deque([(start,0)])
    seen={start}
    while todo:
        sets,n=todo.popleft()
        if all(len(S)==1 for S in sets):return n
        for maps in zip(*factors):
            nxt=tuple(frozenset(f[s] for s in S) for f,S in zip(maps,sets))
            if nxt not in seen:
                seen.add(nxt)
                todo.append((nxt,n+1))
    raise AssertionError

def run(k,d,b):
    count=cases=0
    options=[tuple(x for x in range(d) if mask>>x&1) for mask in range(1,2**d)]
    rows={(S,r):[c for c in product(range(r+1),repeat=d) if sum(c)==r
                 and all(x in S or not c[x] for x in range(d))] for S in options for r in range(b+1)}
    for sets in product(options,repeat=k):
        for R in product(range(b+1),repeat=k):
            L=min(sum(t) for t in product(range(max(R)+1),repeat=d)
                  if all(sum(t[x] for x in S)>=r for S,r in zip(sets,R)))
            U=max(sum(r for x,r in zip(M,R) if x>=0)
                  for M in product(*(S+(-1,) for S in sets))
                  if len(set(M)-{-1})==k-M.count(-1))
            found=set()
            for C in product(*(rows[key] for key in zip(sets,R))):
                m=threshold(C)
                assert m==sum(map(max,zip(*C)))
                assert all(threshold((c,))==r for c,r in zip(C,R))
                found.add(m)
                count+=1
            assert found==set(range(L,U+1))
            cases+=1
    print(k,d,b,cases,count)
for k in range(1,4):
    for d in range(1,4):
        run(k,d,2)
run(2,2,5)
