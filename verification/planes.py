"""Count paths through the legal coordinate planes using bit sets and exact integers."""
from functools import cache
from itertools import product

def count(n):
    def bounds(a, b):
        return max(0, a+b-n), min(a,b)

    @cache
    def rows(i, j):
        low, high = bounds(i,j)
        result = []
        for steps in product(range(low,high+1),repeat=n):
            if sum(steps) != i*j:
                continue
            row = [0]
            for delta in steps:
                row.append(row[-1]+delta)
            result.append(tuple(row))
        return result

    def planes(i):
        # A path through rows checks both in-plane directions, including the faces.
        prefixes=[(rows(i,0)[0],)]
        for j in range(1,n+1):
            new=[]
            for prefix in prefixes:
                for row in rows(i,j):
                    if all(lo <= v-u <= hi for k,(v,u) in enumerate(zip(row,prefix[-1]))
                           for lo,hi in [bounds(i,k)]):
                        new.append(prefix+(row,))
            prefixes=new
        return [tuple(row[k] for row in plane for k in range(n+1)) for plane in prefixes]

    prior=planes(0)
    weights=[1]
    stats=[(len(prior),sum(weights))]
    for i in range(1,n+1):
        after=planes(i)
        # For each site and possible next value, index compatible predecessor planes.
        sites=[]
        for j in range(1,n):
            for k in range(1,n):
                p=j*(n+1)+k
                lo,hi=bounds(j,k)
                value_masks={}
                for idx,plane in enumerate(prior):
                    v=plane[p];value_masks[v]=value_masks.get(v,0)|(1<<idx)
                next_masks={}
                for v in {a[p] for a in after}:
                    next_masks[v]=sum(value_masks.get(w,0) for w in range(v-hi,v-lo+1))
                sites.append((p,next_masks))
        # Sum arbitrary predecessor weights by looking at each binary digit independently.
        bits=[0]*max(weights).bit_length()
        for idx,w in enumerate(weights):
            while w:
                digit=w&-w;bits[digit.bit_length()-1] |= 1<<idx;w-=digit
        all_predecessors=(1<<len(prior))-1
        new_weights=[]
        for plane in after:
            mask=all_predecessors
            for p,lookup in sites:
                mask &= lookup[plane[p]]
            new_weights.append(sum((mask & b).bit_count()<<k for k,b in enumerate(bits)))
        weights,prior=new_weights,after
        stats.append((len(prior),sum(weights)))
    assert len(weights)==1
    return weights[0],stats

if __name__=='__main__':
    for order in range(1,6):
        total, layers=count(order)
        print(order,total,layers,flush=True)
