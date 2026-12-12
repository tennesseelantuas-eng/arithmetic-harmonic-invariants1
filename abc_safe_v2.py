import math, time, heapq, random, csv, argparse
from bisect import bisect_right
from pathlib import Path
from datetime import datetime

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--limit', type=int, default=5000)
    args = parser.parse_args()
    limit = args.limit
    if not 3 <= limit <= 100000:
        parser.error('limit must be between 3 and 100000')
    budget, seconds, seed = 300000, 60, 69
    start = time.monotonic()
    rad = [1]*(limit+1)
    powers = []
    for p in range(2, limit+1):
        if rad[p] == 1:
            for k in range(p, limit+1, p):
                rad[k] *= p
            n = p
            while n < limit:
                powers.append(n)
                n *= p
    powers.sort()
    offsets = [0]
    for i,a in enumerate(powers):
        offsets.append(offsets[-1]+max(0,bisect_right(powers,limit-a)-i-1))
    total = offsets[-1]
    count = min(total,budget)
    # Affine permutation: no duplicate ranks, constant memory.
    rng = random.Random(seed)
    step = rng.randrange(1,total) if total>1 else 1
    while math.gcd(step,total)!=1 and total>1:
        step = rng.randrange(1,total)
    origin = rng.randrange(total) if total else 0
    best, groups = [], {}
    examined = valid = 0
    status = 'completed' if count==total else 'pair budget reached'
    try:
        for k in range(count):
            if time.monotonic()-start >= seconds:
                status = 'time budget reached'; break
            rank = (origin+k*step)%total
            i = bisect_right(offsets,rank)-1
            j = i+1+rank-offsets[i]
            a,b = powers[i],powers[j]
            examined += 1
            if rad[a]!=rad[b]:
                valid += 1
                c=a+b; r=rad[a]*rad[b]*rad[c]; core=c//rad[c]
                q=math.log(c)/math.log(r)
                item=(q,a,b,c,r,core)
                if len(best)<5: heapq.heappush(best,item)
                elif item>best[0]: heapq.heapreplace(best,item)
                if core>1:
                    lo,hi=groups.get(core,(item,item))
                    groups[core]=(min(lo,item),max(hi,item))
            if examined%25000==0: print(f'{examined:,}/{total:,}',flush=True)
    except KeyboardInterrupt:
        status='interrupted'
    coverage=100*examined/total if total else 100
    lines=[f'Status: {status}',f'Limit={limit} seed={seed} examined={examined} total={total} valid={valid} coverage={coverage:.4f}%',f'Elapsed={time.monotonic()-start:.3f}s']
    rows=[]
    def add(kind,item):
        q,a,b,c,r,core=item
        rows.append((kind,a,b,c,r,core,math.log(core),q,q-1))
        lines.append(f'{kind}: {a}+{b}={c} | q={q:.6f} | eps={q-1:.6f} | core={core}')
    for item in sorted(best,reverse=True): add('top',item)
    ranked=heapq.nlargest(5,((hi[0]-lo[0],core,lo,hi) for core,(lo,hi) in groups.items() if hi[0]>lo[0]))
    for spread,core,lo,hi in ranked:
        lines.append(f'core={core} delta_q={spread:.6f}')
        add('min',lo); add('max',hi)
    stem=f'abc_v2_{datetime.now():%Y%m%d_%H%M%S_%f}'
    report='\n'.join(lines)+'\n'
    print(report)
    with Path(stem+'.txt').open('x',encoding='utf-8') as f: f.write(report)
    with Path(stem+'.csv').open('x',newline='',encoding='utf-8') as f:
        w=csv.writer(f); w.writerow(['kind','a','b','c','rad_abc','core','D','q','epsilon']); w.writerows(rows)
    print('Saved:',stem+'.txt',stem+'.csv')

if __name__=='__main__': main()
