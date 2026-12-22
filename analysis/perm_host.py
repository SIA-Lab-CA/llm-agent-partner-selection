import sys
import json,random,collections as C
R=[json.loads(l) for l in open(sys.argv[1] if len(sys.argv)>1 else "data/study1/selection_trials.jsonl")]
hosts=[r['host'] for r in R];ch=[r['choice_persona'] for r in R]
G=C.defaultdict(list)
for i,r in enumerate(R):G[(r['cat'],r['inst'])].append(i)
random.seed(20261221);N=20000
H=["O+","C+","E+","A+","N+"];tot=[];per={h:[] for h in H}
for _ in range(N):
    hs=hosts[:]
    for g in G.values():
        v=[hosts[i] for i in g];random.shuffle(v)
        for i,x in zip(g,v):hs[i]=x
    m=[(a,b) for a,b in zip(hs,ch) if a==b]
    tot.append(len(m));c=C.Counter(a for a,_ in m)
    for h in H:per[h].append(c[h])
obs=sum(a==b for a,b in zip(hosts,ch));tot.sort()
print("pooled",obs,sum(tot)/N,tot[int(.025*N)],tot[int(.975*N)-1],"n<=obs",sum(t<=obs for t in tot))
for h in H:
    o=sum(1 for a,b in zip(hosts,ch) if a==h and b==h);d=per[h]
    print(h,o,round(sum(d)/N,1),"n<=",sum(x<=o for x in d),"n>=",sum(x>=o for x in d))
