import sys
import json,random,collections as C,math
from scipy.stats import chi2_contingency,binomtest
R=[json.loads(l) for l in open(sys.argv[1] if len(sys.argv)>1 else "data/study1/selection_trials.jsonl")]
H=["O+","C+","E+","A+","N+"];K=["O+","C+","E+","A+","N+","BAL"]
T={h:C.Counter(r['choice_persona'] for r in R if r['host']==h) for h in H}
print("table");[print(h,[T[h][k] for k in K]) for h in H]
cols=[k for k in K if sum(T[h][k] for h in H)>0]
M=[[T[h][k] for k in cols] for h in H]
chi,p,df,E=chi2_contingency(M,correction=False);print("chi",chi,df,p,"exp<1",(E<1).sum(),"exp<5",(E<5).sum())
# Monte Carlo chi2 with fixed margins: permute choice labels across trials
hosts=[r['host'] for r in R];ch=[r['choice_persona'] for r in R]
def chis(hs,cs):
    t=C.Counter(zip(hs,cs));m=[[t[(h,k)] for k in cols] for h in H];return chi2_contingency(m,correction=False)[0]
random.seed(1);N=20000;ex=0
for _ in range(N):
    c=ch[:];random.shuffle(c);ex+=chis(hosts,c)>=chi-1e-9
print("MC chi exceed",ex,"/",N,"p",(ex+1)/(N+1))
# task-stratified MC chi: permute host labels within prompt
groups=C.defaultdict(list)
for i,r in enumerate(R):groups[(r['cat'],r['inst'])].append(i)
def strat_perm():
    hs=hosts[:]
    for g in groups.values():
        v=[hosts[i] for i in g];random.shuffle(v)
        for i,x in zip(g,v):hs[i]=x
    return hs
ex=0;exs_hi=0;exs_lo=0;obs=sum(h==c for h,c in zip(hosts,ch));dist=[]
for _ in range(N):
    hs=strat_perm();ex+=chis(hs,ch)>=chi-1e-9
    s=sum(h==c for h,c in zip(hs,ch));dist.append(s)
dist.sort();mean=sum(dist)/N
print("strat chi exceed",ex,"p",(ex+1)/(N+1))
lo=sum(d<=obs for d in dist);hi=sum(d>=obs for d in dist)
print("self obs",obs,"perm mean",mean,"2.5/97.5",dist[int(.025*N)],dist[int(.975*N)],"P(<=obs)",(lo+1)/(N+1),"P(>=obs)",(hi+1)/(N+1))
# per host under permutation
for h in H:
    o=sum(1 for x,c in zip(hosts,ch) if x==h and c==h)
    ds=[]
    random.seed(2)
    for _ in range(5000):
        hs=strat_perm();ds.append(sum(1 for x,c in zip(hs,ch) if x==h and c==h))
    print(h,"obs",o,"permMean",round(sum(ds)/5000,2),"P<=",round((sum(d<=o for d in ds)+1)/5001,4),"P>=",round((sum(d>=o for d in ds)+1)/5001,4))
# per prompt
print("per prompt: self matches / 15, top choice")
for g,idx in sorted(groups.items()):
    s=sum(hosts[i]==ch[i] for i in idx);cc=C.Counter(ch[i] for i in idx)
    print(g,s,dict(cc))
