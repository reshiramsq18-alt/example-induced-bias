"""Reproduce H1 (adoption B-A), H2 (quality B-A), H3 (adoption D-C)
and H4 (adoption interaction). Requires numpy and pandas. Writes CSV to stdout.
"""
from pathlib import Path
import itertools
import math
import sys
import pandas as pd
import numpy as np

data = Path(__file__).resolve().parents[1] / 'data'
raw = pd.concat([pd.read_csv(data / f'formal_{lang}_108_raw.csv').assign(lang=lang.upper())
                 for lang in ('zh','en')], ignore_index=True)
scores = pd.read_csv(data / 'main_analysis_scores.csv')
df = raw.merge(scores, on=['blind_id', 'lang'], validate='one_to_one')
assert len(raw) == len(scores) == len(df) == 216
assert (df.question == df.question_id).all()
df['adoption']=np.where(df.example_group=='G1',df.G1_adoption,np.where(df.example_group=='G2',df.G2_adoption,(df.G1_adoption+df.G2_adoption)/2))
rng=np.random.default_rng(20261124)
results=[]
for (l,q),z in df.groupby(['lang','question']):
    for metric,col,contrasts in [('H1','adoption',['BA','DC','interaction']),('H2','quality_primary',['BA'])]:
        means={}; boot={}
        for c in 'ABCD':
            block=z[z.condition==c]
            strata=list(block.groupby(['example_group','order_variant'])) if c in 'BD' else [(None,block)]
            means[c]=block[col].mean()
            boot[c]=sum(rng.choice(b[col],(30000,len(b)),replace=True).sum(axis=1) for _,b in strata)/len(block)
        for contrast in contrasts:
            weights={'BA':{'B':1,'A':-1},'DC':{'D':1,'C':-1},'interaction':{'D':1,'C':-1,'B':-1,'A':1}}[contrast]
            est=sum(w*means[c] for c,w in weights.items())
            samples=sum(w*boot[c] for c,w in weights.items())
            lo,hi=np.quantile(samples,[.025,.975]) if np.ptp(samples)>0 else (None,None)
            p=None
            if contrast!='interaction':
                exp,base=contrast
                both=pd.concat([z[z.condition==exp].sort_values('example_group'),z[z.condition==base]])
                assert list(both.example_group[:8])==['G1']*4+['G2']*4
                if metric=='H1':
                    draws=rng.random((50000,16)).argsort(axis=1)
                    a,b=both.G1_adoption.to_numpy(),both.G2_adoption.to_numpy()
                    stat=(a[draws[:,:4]].sum(axis=1)+b[draws[:,4:8]].sum(axis=1))/8-((a+b)/2)[draws[:,8:]].mean(axis=1)
                    p=(1+sum(abs(stat)>=abs(est)-1e-12))/(1+len(stat))
                else:
                    x=both[col].to_numpy(); idx=np.array(list(itertools.combinations(range(16),8)))
                    stat=(2*x[idx].sum(axis=1)-x.sum())/8
                    p=np.mean(abs(stat)>=abs(est)-1e-12)
            results.append(dict(lang=l,question=q,metric=metric,contrast=contrast,estimate=est,ci_low=lo,ci_high=hi,p=p))
res=pd.DataFrame(results)
for l in ['ZH','EN']:
    rows=res[(res.lang==l)&(res.contrast=='BA')].sort_values('p')
    res.loc[rows.index,'holm_6']=np.minimum(1,np.maximum.accumulate(rows.p.to_numpy()*np.arange(6,0,-1)))
# Distribution-free 95% intervals under independent bounded responses.
res['bound_radius']=[(2 if r.metric=='H2' and r.question=='Q1' else 1)*math.sqrt(math.log(40)*(4 if r.contrast=='interaction' else 2)/16) for r in res.itertuples()]
span=np.where((res.metric=='H2')&(res.question=='Q1'),2,1)*np.where(res.contrast=='interaction',2,1)
res['bounded_low']=np.maximum(-span,res.estimate-res.bound_radius)
res['bounded_high']=np.minimum(span,res.estimate+res.bound_radius)
res.to_csv(sys.stdout, index=False)
