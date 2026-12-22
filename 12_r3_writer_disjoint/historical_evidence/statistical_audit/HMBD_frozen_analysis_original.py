sev=(stress_df.groupby(['dataset','variant','seed','family','severity_norm']).agg(
    retention=('retention','mean'),flip_rate=('flip_rate','mean'),js_mean=('js_mean','mean'),p10=('per_class_retention_p10','mean')
).reset_index())
sev.to_csv(OUT/'severity_seed_curves.csv',index=False)
trap=np.trapezoid if hasattr(np,'trapezoid') else np.trapz
auc=[]
for (ds,v,s,f),g in sev.groupby(['dataset','variant','seed','family']):
    g=g.sort_values('severity_norm');x=np.r_[0.,g.severity_norm.to_numpy(float)]
    ret=np.r_[1.,g.retention.to_numpy(float)];flip=np.r_[0.,g.flip_rate.to_numpy(float)]
    js=np.r_[0.,g.js_mean.to_numpy(float)];p10=np.r_[1.,g.p10.to_numpy(float)]
    auc.append({'dataset':ds,'variant':v,'seed':int(s),'family':f,
                'retention_auc':float(trap(ret,x)),'flip_auc':float(trap(flip,x)),
                'js_auc':float(trap(js,x)),'p10_auc':float(trap(p10,x)),
                'retention_at_max':float(g.iloc[-1].retention)})
auc_df=pd.DataFrame(auc);auc_df.to_csv(OUT/'retention_auc_by_seed_family.csv',index=False)

seed_ep=(auc_df.groupby(['variant','seed']).agg(
    mean_retention_auc=('retention_auc','mean'),
    worst_family_retention_auc=('retention_auc','min'),
    worst_retention_at_max=('retention_at_max','min'),
    mean_flip_auc=('flip_auc','mean'),mean_js_auc=('js_auc','mean'),mean_p10_auc=('p10_auc','mean')
).reset_index())
seed_ep=seed_ep.merge(clean_df[['variant','seed','macro_f1','accuracy','ece','nll']],on=['variant','seed'],how='left')
seed_ep.to_csv(OUT/'seed_level_endpoints.csv',index=False)

score=(seed_ep.groupby('variant').agg(
    clean_macro_f1=('macro_f1','mean'),clean_std=('macro_f1','std'),
    mean_retention_auc=('mean_retention_auc','mean'),worst_family_retention_auc=('worst_family_retention_auc','mean'),
    worst_retention_at_max=('worst_retention_at_max','mean'),mean_flip_auc=('mean_flip_auc','mean'),
    mean_js_auc=('mean_js_auc','mean'),mean_p10_auc=('mean_p10_auc','mean')
).reset_index())
score.to_csv(OUT/'method_scorecard.csv',index=False);display(score)

def exact_signed_rank_two_sided(diffs,tol=1e-15):
    d=np.asarray(diffs,dtype=float);d=d[np.abs(d)>tol]
    if len(d)==0:return {'n_nonzero':0,'statistic':0.0,'p_value':1.0}
    ranks=rankdata(np.abs(d),method='average');obs=abs(float(np.sum(np.sign(d)*ranks)))
    vals=[]
    for signs in product([-1.0,1.0],repeat=len(d)):
        vals.append(abs(float(np.dot(np.asarray(signs),ranks))))
    vals=np.asarray(vals)
    return {'n_nonzero':int(len(d)),'statistic':obs,'p_value':float(np.mean(vals>=obs-1e-12))}

def paired_bootstrap_mean_ci(diffs,n_boot=BOOTSTRAP_DRAWS,seed=260907):
    d=np.asarray(diffs,dtype=float);rng=np.random.default_rng(seed)
    idx=rng.integers(0,len(d),size=(n_boot,len(d)));means=d[idx].mean(axis=1)
    return float(np.quantile(means,.025)),float(np.quantile(means,.975))

g=seed_ep[seed_ep.variant=='G-HSPAIN'].set_index('seed')
l=seed_ep[seed_ep.variant=='LaplacianNorm-CNN'].set_index('seed')
primary_d=np.array([g.loc[s,PRIMARY_ENDPOINT]-l.loc[s,PRIMARY_ENDPOINT] for s in ALL_SEEDS],dtype=float)
clean_d=np.array([g.loc[s,'macro_f1']-l.loc[s,'macro_f1'] for s in ALL_SEEDS],dtype=float)
ptest=exact_signed_rank_two_sided(primary_d);ci_lo,ci_hi=paired_bootstrap_mean_ci(primary_d)

exg=exact_df[exact_df.variant=='G-HSPAIN']
all_g_cert=bool(clean_df[clean_df.variant=='G-HSPAIN'].cert_pass.astype(bool).all())
all_anchor_identity=bool(clean_df.anchor_fingerprint_unchanged.astype(bool).all())
exact_pred_zero=bool(float(exg.prediction_flip_rate.max())==0.0)
exact_gate_zero=bool(float(exg.gate_decision_flip_rate.max())==0.0)

primary_row={
    'dataset':DATASET_NAME,'primary_endpoint':PRIMARY_ENDPOINT,'comparison':'G-HSPAIN - LaplacianNorm-CNN',
    'mean_delta':float(primary_d.mean()),'median_delta':float(np.median(primary_d)),
    'wins':int((primary_d>0).sum()),'losses':int((primary_d<0).sum()),'ties':int((primary_d==0).sum()),
    'bootstrap95_lo':ci_lo,'bootstrap95_hi':ci_hi,
    'exact_signed_rank_n_nonzero':ptest['n_nonzero'],'exact_signed_rank_statistic':ptest['statistic'],
    'p_two_sided_exact':ptest['p_value'],
    'primary_direction_pass':bool(primary_d.mean()>0),
    'primary_p_pass':bool(ptest['p_value']<PRIMARY_ALPHA),
    'mean_clean_macro_f1_delta':float(clean_d.mean()),'clean_guard_min_delta':CLEAN_GUARD_MIN_DELTA,
    'clean_guard_pass':bool(clean_d.mean()>=CLEAN_GUARD_MIN_DELTA),
    'all_g_hspain_posttraining_certifications_pass':all_g_cert,
    'exact_prediction_flips_zero':exact_pred_zero,'exact_gate_flips_zero':exact_gate_zero,
    'all_shared_anchor_fingerprints_unchanged':all_anchor_identity,
}
primary_row['INDEPENDENT_EXTERNAL_CONFIRMATION']=bool(
    primary_row['primary_direction_pass'] and primary_row['primary_p_pass'] and primary_row['clean_guard_pass'] and
    all_g_cert and exact_pred_zero and exact_gate_zero and all_anchor_identity
)
primary_df=pd.DataFrame([primary_row]);primary_df.to_csv(OUT/'PRIMARY_EXTERNAL_CONFIRMATION.csv',index=False)
print('\nPREDECLARED PRIMARY RESULT');display(primary_df)
print('INDEPENDENT_EXTERNAL_CONFIRMATION =',primary_row['INDEPENDENT_EXTERNAL_CONFIRMATION'])

# Secondary paired endpoints. These are not part of the primary confirmation rule.
endpoint_specs={
    'clean_macro_f1':('macro_f1','higher'),
    'mean_retention_auc':('mean_retention_auc','higher'),
    'worst_family_retention_auc':('worst_family_retention_auc','higher'),
    'worst_retention_at_max':('worst_retention_at_max','higher'),
    'mean_flip_auc':('mean_flip_auc','lower'),
    'mean_js_auc':('mean_js_auc','lower'),
    'mean_p10_auc':('mean_p10_auc','higher'),
}
rows=[]
for comparator in ['LaplacianNorm-CNN']:
    b=seed_ep[seed_ep.variant==comparator].set_index('seed')
    for endpoint,(col,direction) in endpoint_specs.items():
        d=np.array([g.loc[s,col]-b.loc[s,col] for s in ALL_SEEDS],dtype=float)
        t=exact_signed_rank_two_sided(d);lo,hi=paired_bootstrap_mean_ci(d,seed=260907+len(rows)+1)
        rows.append({'comparison':f'G-HSPAIN - {comparator}','endpoint':endpoint,'preferred_direction':direction,
                     'mean_delta':float(d.mean()),'median_delta':float(np.median(d)),
                     'wins_positive':int((d>0).sum()),'losses_negative':int((d<0).sum()),'ties':int((d==0).sum()),
                     'bootstrap95_lo':lo,'bootstrap95_hi':hi,'p_two_sided_exact_secondary':t['p_value']})
secondary_df=pd.DataFrame(rows);secondary_df.to_csv(OUT/'secondary_paired_statistics.csv',index=False)
display(secondary_df)

fam_rows=[]
for family in sorted(auc_df.family.unique()):
    gg=auc_df[(auc_df.variant=='G-HSPAIN')&(auc_df.family==family)].set_index('seed')
    for comparator in ['LaplacianNorm-CNN']:
        bb=auc_df[(auc_df.variant==comparator)&(auc_df.family==family)].set_index('seed')
        d=np.array([gg.loc[s,'retention_auc']-bb.loc[s,'retention_auc'] for s in ALL_SEEDS],dtype=float)
        t=exact_signed_rank_two_sided(d)
        fam_rows.append({'family':family,'comparison':f'G-HSPAIN - {comparator}',
                         'mean_retention_auc_delta':float(d.mean()),'median_delta':float(np.median(d)),
                         'wins':int((d>0).sum()),'losses':int((d<0).sum()),'ties':int((d==0).sum()),
                         'p_two_sided_exact_secondary':t['p_value']})
family_df=pd.DataFrame(fam_rows);family_df.to_csv(OUT/'family_retention_deltas.csv',index=False)
display(family_df)

clean_gate=gate_df[gate_df.split=='test_clean'].copy()
gate_summary=pd.DataFrame([{
    'dataset':DATASET_NAME,'seeds':int(clean_gate.seed.nunique()),
    'mean_intervention_rate':float(clean_gate.intervention_rate.mean()),
    'beneficial_corrections':int(clean_gate.beneficial_corrections.sum()),
    'harmful_interventions':int(clean_gate.harmful_interventions.sum()),
    'net_corrections':int(clean_gate.net_corrections.sum()),
    'possible_benefits':int(clean_gate.possible_benefits.sum()),
    'benefit_to_harm_ratio':float(clean_gate.beneficial_corrections.sum()/max(clean_gate.harmful_interventions.sum(),1)),
    'mean_gate_score_test':float(clean_gate.mean_gate_score_test.mean()),
}])
gate_summary.to_csv(OUT/'gate_behavior_summary.csv',index=False);display(gate_summary)

exact_summary=(exact_df.groupby('variant').agg(
    max_prediction_flip_rate=('prediction_flip_rate','max'),max_prob_dev=('max_prob_dev','max'),
    max_gate_decision_flip_rate=('gate_decision_flip_rate','max')
).reset_index())
exact_summary.to_csv(OUT/'exact_planar_summary.csv',index=False);display(exact_summary)
