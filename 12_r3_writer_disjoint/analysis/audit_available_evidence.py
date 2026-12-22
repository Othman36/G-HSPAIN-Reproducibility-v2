"""Audit the available frozen manifests and displayed summaries without fitting models.
The check is NOT a replay of predictions, bootstrap draws, or model inference.
Use --images with the authorized original Regular18 ZIP to verify all image bytes.
"""
import argparse, hashlib, json, itertools, zipfile, io
from pathlib import Path
import numpy as np
import pandas as pd
from PIL import Image

P = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--images',type=Path)
parser.add_argument('--receipt',type=Path)
args = parser.parse_args()
F = P/'writer_disjoint/frozen_protocol'
T = P/'writer_disjoint/notebook_displayed_tables'
def read(n): return pd.read_csv(T/(n+'.csv'))
def manifest(n): return pd.read_csv(F/(n+'.csv'))
def require(ok,msg):
    if not ok: raise RuntimeError(msg)
def digest(b): return hashlib.sha256(b).hexdigest()
def same_counts(a,b,cols): require(all(int(a[c])==int(b[c]) for c in cols),'aggregate count mismatch')
m=manifest('ahawp_regular18_image_manifest')
h=manifest('image_sha256')
s=manifest('ahawp_regular18_writer_partition_manifest')
o=manifest('ahawp_regular18_outer_writer_folds')
protocol=json.loads((F/'ahawp_regular18_protocol.json').read_text())
S=set(protocol['seeds']); folds=set(range(1,6)); expected=set(itertools.product(folds,S))
require(protocol['revision']=='R3-grouped-v1' and protocol['gate_threshold']==.5 and protocol['stress_draws_per_pair']==52,'Frozen protocol mismatch')
require(len(m)==14740 and m.filename.is_unique and m.class_label.nunique()==18 and m.writer_id.nunique()==82 and set(m.variation_name)=={'regular'},'Wrong dataset')
require(h.filename.is_unique and h.sha256.is_unique and h.sha256.str.fullmatch('[0-9a-f]{64}').all(),'Hash manifest invalid')
a=m.merge(h,on=['filename','class_label','writer_id'],validate='one_to_one')
require(len(a)==len(m)==len(h),'Hash alignment failed')
require(len(s)==410 and not s.duplicated(['outer_fold','writer_id']).any() and set(s.outer_fold)==folds,'Writer partitions invalid')
require(o.writer_id.is_unique and set(o.writer_id)==set(m.writer_id),'Outer fold invalid')
require(set(zip(o.writer_id,o.outer_test_fold))==set(zip(s.loc[s.partition=='test','writer_id'],s.loc[s.partition=='test','outer_fold'])),'Test fold mismatch')
part=[]
for fold,g in s.groupby('outer_fold'):
    require(set(g.writer_id)==set(m.writer_id) and set(g.partition)=={'train','validation','gate_holdout','test'},'Incomplete fold')
    for role,z in g.groupby('partition'):
        v=m[m.writer_id.isin(z.writer_id)]
        require(v.class_label.nunique()==18,'Missing class')
        part.append(dict(fold=fold,partition=role,writers=len(z),images=len(v)))
require(pd.DataFrame(part).sort_values(['fold','partition']).reset_index(drop=True).equals(read('writer_partitions').sort_values(['fold','partition']).reset_index(drop=True)),'Partition counts disagree with executed display')
images_checked=0
source_archive_hash=None
if args.images:
    with zipfile.ZipFile(args.images) as z:
        names=z.namelist()
        require(len(names)==len(set(names)),'Duplicate ZIP entries')
        paths={x for x in names if not x.endswith('/')}
        lookup={}
        for x in paths: lookup.setdefault(Path(x).name,[]).append(x)
        for r in a.itertuples():
            candidates=lookup.get(r.filename,[])
            require(len(candidates)==1,'Missing or ambiguous image: '+r.filename)
            b=z.read(candidates[0]); require(digest(b)==r.sha256,'Source image hash mismatch '+r.filename)
            with Image.open(io.BytesIO(b)) as im: im.verify()
            require(r.filename.startswith(r.writer_id+'_'+r.class_label+'_regular_'),'Filename metadata mismatch')
            images_checked+=1
    source_archive_hash=digest(args.images.read_bytes())
run=read('40_clean_run_summaries')
gate=read('40_gate_fit_calibration_checks')
num=read('40_numerical_audits')
for t in (run,gate,num):
    require(len(t)==40 and set(zip(t.fold,t.seed))==expected,'40 run coverage mismatch')
require(gate.source_overlap.eq(0).all(),'Gate source overlap')
require(gate['mode'].eq('source_group_stratified').all(),'Unexpected gate mode in displayed table')
require((gate.fit+gate.cal).eq(gate.fold.map({r['fold']:r['images'] for r in part if r['partition']=='gate_holdout'})).all(),'Gate size mismatch')
require(num['pass'].all() and num.anchor_unchanged.all() and num.prediction_flip_rate.eq(0).all() and num.gate_decision_flip_rate.eq(0).all(),'Numerical audit or anchor mismatch')
c=['n_examples','accepted','beneficial_corrections','harmful_interventions','neutral_accepted','net_corrections','possible_benefits','changed_prediction']
cor=read('corrupted_family_severity')
cs=read('clean_interventions_by_seed')
for t in [run,cor,cs]:
    require((t.accepted==t.beneficial_corrections+t.harmful_interventions+t.neutral_accepted).all(),'Benefit/harm totals fail')
    require((t.net_corrections==t.beneficial_corrections-t.harmful_interventions).all(),'Net count fails')
    rate='intervention_rate' if 'intervention_rate' in t else 'acceptance_rate'
    require(np.allclose(t[rate],t.accepted/t.n_examples,rtol=0,atol=5.1e-7),'Rounded rate fails')
require(len(cor)==32 and not cor.duplicated(['family','severity']).any() and set(cor.severity)=={.25,.5,.75,1.},'Family severity grid fails')
draws={'clipped_planar':2,'piecewise_planar':2,'quadratic_field':2,'multiplicative_field':2,'vignette':1,'gamma_dark':1,'gamma_bright':1,'noise':2}
require(set(cor.family)==set(draws) and (cor.n_examples==cor.family.map(draws)*14740*8).all(),'Corrupted sample/view counts disagree')
require(run.n_examples.sum()==14740*8 and cor.n_examples.sum()==14740*8*52,'Total sample/view count mismatch')
same_counts(run[c].sum(),read('clean_interventions').iloc[0],c)
same_counts(cs[c].sum(),read('clean_interventions').iloc[0],c)
same_counts(cor[c].sum(),read('corrupted_intervention_total').iloc[0],c)
for seed,q in run.groupby('seed'): same_counts(q[c].sum(),cs[cs.seed==seed].iloc[0],c)
p=read('paired_statistics_10_comparisons')
require(len(p)==10 and p.n_seeds.eq(8).all() and (p.wins+p.ties+p.losses).eq(8).all(),'Paired summary invalid')
p0=p.p_exact_signed_rank.to_numpy();ix=np.argsort(p0);holm=np.empty(len(p0));holm[ix]=np.minimum(1,np.maximum.accumulate((len(p0)-np.arange(len(p0)))*p0[ix]))
# Notebook display rounded to 6 decimal places (multiplication can amplify rounding).
require(np.allclose(holm,p.p_holm_signed_rank,atol=5.1e-6,rtol=0),'Holm values disagree')
original=json.loads((P/'writer_disjoint/executed/08_executed.ipynb').read_text())
primary=None
for cell in original['cells']:
    for out in cell.get('outputs',[]):
        text=''.join(out.get('text',[]))
        if '"writer_cluster_ci95"' in text and '"confirmatory_superiority_claim"' in text:
            start=text.index('{'); primary=json.JSONDecoder().raw_decode(text[start:])[0]
require(primary is not None and primary['bootstrap_draws']==50000 and primary['n_writers']==82 and primary['n_seeds']==8 and primary['confirmatory_superiority_claim'] is False,'Primary output inconsistent')
q=read('clean_pooled_oof_seed_metrics').pivot(index='seed',columns='variant',values='macro_f1')
require(abs((q['G-HSPAIN']-q['LaplacianNorm-CNN']).mean()-primary['delta'])<1.1e-6,'Rounded OOF means do not support primary point estimate')
result={
    'status':'PASS_AVAILABLE_EVIDENCE_ONLY',
    'no_training':True,
    'unique_images':len(m),'writers':m.writer_id.nunique(),'forms':m.class_label.nunique(),'writer_assignment_rows':len(s),
    'source_images_bytes_verified':images_checked,'source_archive_sha256':source_archive_hash,
    'writer_overlap_within_each_fold':0,'each_writer_tested_once':True,
    'displayed_run_coverage':40,'displayed_gate_source_overlap':0,
    'reported_numerical_discrete_passes':int(num['pass'].sum()),
    'reported_max_deviations':{c:float(num[c].max()) for c in ['logit_max_dev','prob_max_dev','gate_score_max_dev']},
    'clean':{k:int(v) for k,v in run[c].sum().items()},'corrupted_views':{k:int(v) for k,v in cor[c].sum().items()},
    'checked_holm_from_rounded_displays':True,'executed_primary_output_not_recomputed':primary,
    'raw_fold_artifacts_reverified_here':False,'bootstrap_draws_recomputed_here':False,
    'scope':'Manifest and table consistency, image-byte verification if supplied; not checkpoint or prediction replay.'
}
payload=json.dumps(result,indent=2)
if args.receipt: args.receipt.write_text(payload+'\n')
print(payload)
