"""Audit the separate corruption-trained-gate runs, not the canonical primary runs."""
from pathlib import Path
import pandas as pd
import numpy as np
import json, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parent
SEEDS={42,123,2026,7,999,314,777,2024}
KEY=['dataset','seed','family','severity_norm']
counts=['beneficial_corrections','harmful_interventions','neutral_accepted','net_corrections','n_examples']
rates=['intervention_rate','anchor_accuracy','proposal_accuracy','final_accuracy','mean_gate_score']
records=[]; allseed=[]
for ds in ['AHCD','HIJJA']:
    folder=ROOT/'raw'/ds
    z=pd.read_csv(folder/'stress_long.csv')
    d=pd.read_csv(folder/'stress_draw_level.csv')
    diag=pd.read_csv(folder/'gate_training_diagnostics.csv')
    assert len(z)==256 and len(d)==672 and set(z.seed)==SEEDS and set(d.seed)==SEEDS
    assert not z.duplicated(KEY).any() and not d.duplicated(KEY+['draw']).any()
    assert (z.groupby('seed').size()==32).all() and (d.groupby('seed').size()==84).all()
    assert set(z.severity_norm)=={.25,.5,.75,1.0} and z.family.nunique()==8
    for t in (z,d):
        assert (t.net_corrections==t.beneficial_corrections-t.harmful_interventions).all()
        assert np.allclose(t.intervention_rate*t.n_examples,t.beneficial_corrections+t.harmful_interventions+t.neutral_accepted,atol=1e-7,rtol=0)
        assert np.allclose((t.final_accuracy-t.anchor_accuracy)*t.n_examples,t.net_corrections,atol=1e-7,rtol=0)
    assert (d.gate_tau==.5).all() and (diag.gate_tau_frozen==.5).all()
    assert set(diag.seed)==SEEDS and len(diag)==8 and (diag.gate_fit_cal_group_overlap==0).all()
    assert (diag.fit_source_images+diag.cal_source_images==diag.unique_source_images).all()
    assert (diag.fit_positive_source_images+diag.cal_positive_source_images==diag.positive_source_images).all()
    assert (diag[['fit_positive_source_images','cal_positive_source_images']]>0).all().all()
    ag=d.groupby(KEY).agg({**{x:'sum' for x in counts},**{x:'mean' for x in rates},'draw':'size'}).reset_index()
    # All draws of a particular seed/family/severity use the same example count.
    assert (d.groupby(KEY).n_examples.nunique()==1).all()
    p=z.merge(ag,on=KEY,validate='one_to_one',suffixes=('_seed','_draw'))
    for x in counts+rates:
        assert np.allclose(p[x+'_seed'],p[x+'_draw'],rtol=0,atol=1e-9),x
    assert (p.n_draws==p.draw).all()
    z['beneficial_rate']=z.beneficial_corrections/z.n_examples
    z['harmful_rate']=z.harmful_interventions/z.n_examples
    z['net_rate']=z.net_corrections/z.n_examples
    rename={'intervention_rate':'intervention_rate','beneficial_corrections':'beneficial','harmful_interventions':'harmful','neutral_accepted':'neutral','net_corrections':'net','final_accuracy':'final_accuracy','anchor_accuracy':'anchor_accuracy','proposal_accuracy':'proposal_accuracy','net_rate':'net_rate','beneficial_rate':'beneficial_rate','harmful_rate':'harmful_rate'}
    g=z.rename(columns=rename).groupby(['dataset','family','severity_norm'])
    ag=g[list(rename.values())].agg(['mean','std']);ag.columns=['_'.join((x,'sd' if y=='std' else y)) for x,y in ag.columns]
    ag=ag.reset_index();ag['seeds']=8
    published=pd.read_csv(folder/'Comment6_corrupted_gate_behavior_table.csv')
    comp=ag.merge(published,on=['dataset','family','severity_norm','seeds'],suffixes=('_raw','_published'),validate='one_to_one')
    cols=[c for c in published.columns if c not in ['dataset','family','severity_norm','seeds']]
    err=max(float(np.max(np.abs(comp[c+'_raw']-comp[c+'_published']))) for c in cols)
    assert err<1e-9 and len(comp)==32
    records.append({'dataset':ds,'seed_rows':len(z),'draw_rows':len(d),'summary_rows':len(comp),'max_abs_difference_to_source_table':err,'max_gate_fit_cal_group_overlap':int(diag.gate_fit_cal_group_overlap.max()),'threshold':.5,'max_severity_noise':ag.loc[(ag.family=='noise')&(ag.severity_norm==1)].to_dict('records')[0]})
    allseed.append(ag)
    for metric in ['intervention_rate','beneficial','harmful','net']:
        fig,ax=plt.subplots(figsize=(8.8,4.8))
        for family, q in ag.groupby('family'):
            scale=100 if metric=='intervention_rate' else 1
            ax.plot(q.severity_norm,scale*q[metric+'_mean'],marker='o',label=family)
        if metric=='net': ax.axhline(0,color='0.4',lw=.7)
        ax.set(xlabel='Normalized severity',ylabel=('Accepted intervention rate (%)' if metric=='intervention_rate' else metric.capitalize()+' count per seed (summed over draws)'),title=ds)
        ax.legend(ncol=2,fontsize=8);fig.tight_layout();fig.savefig(ROOT/f'{ds}_{metric}.png',dpi=220);plt.close(fig)
final=pd.concat(allseed,ignore_index=True);final.to_csv(ROOT/'recomputed_family_severity.csv',index=False)
# Match the prior manuscript CSV (rounded to six decimals).
old=pd.read_csv(ROOT/'prior_manuscript_aggregate.csv')
c=final.merge(old,on=['dataset','family','severity_norm','seeds'],suffixes=('_new','_old'),validate='one_to_one')
metrics=[x for x in old.columns if x not in ['dataset','family','severity_norm','seeds']]
assert len(c)==64
maxerr=max(float(np.max(np.abs(c[x+'_new']-c[x+'_old']))) for x in metrics)
assert maxerr<=.00000051
summary={'status':'PASS','datasets':records,'matched_prior_manuscript_rows':64,'max_abs_rounded_table_difference':maxerr,'unit':'8 seeds per dataset; counts summed across draws then averaged across seeds; repeated images are not independent'}
(ROOT/'audit_result.json').write_text(json.dumps(summary,indent=2))
print(json.dumps(summary,indent=2))
