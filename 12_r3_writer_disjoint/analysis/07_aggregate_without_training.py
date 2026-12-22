import io, re, json, hashlib, zipfile, itertools, tempfile, shutil
from pathlib import Path, PurePosixPath
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.stats import t, rankdata
from sklearn.metrics import f1_score, accuracy_score, balanced_accuracy_score
from IPython.display import display
# Local path adapter: scientific code below is unchanged from the executed notebook.
import argparse
parser=argparse.ArgumentParser(description="Replay executed R3 analysis; no model training.")
parser.add_argument("--inputs",required=True,type=Path,help="Directory of Kaggle output folders and/or ZIP files")
parser.add_argument("--output",required=True,type=Path,help="Parent directory for a new analysis result")
args=parser.parse_args()
INPUT = args.inputs.resolve()
BASE = args.output.resolve()
if not INPUT.is_dir():
    parser.error("--inputs must be an existing directory")
BASE.mkdir(parents=True, exist_ok=True)
OUT = Path(tempfile.mkdtemp(prefix='AHAWP_R3_FINAL_', dir=BASE))
SEEDS=[42,123,2026,7,999,314,777,2024]
FOLDS=list(range(1,6))
EXPECTED=set(itertools.product(FOLDS,SEEDS))
REVISION='R3-grouped-v1'
N_IMAGES,N_WRITERS,N_CLASSES=14740,82,18
LABELS=list(range(N_CLASSES))
BOOT=2000
A='LaplacianNorm-CNN'; G='G-HSPAIN'; U='Ungated residual proposal'
VARIANTS=[A,G,U]
STRESS_DRAWS={'clipped_planar':2,'piecewise_planar':2,'quadratic_field':2,'multiplicative_field':2,'vignette':1,'gamma_dark':1,'gamma_bright':1,'noise':2}
SEVERITIES=[.25,.5,.75,1.]
def require(ok,msg):
    if not ok: raise RuntimeError(msg)
def sha(data): return hashlib.sha256(data).hexdigest()
def save(df,name):
    df.to_csv(OUT/(name+'.csv'),index=False)
    display(df.head(40))
def jwrite(name,obj): (OUT/name).write_text(json.dumps(obj,indent=2,allow_nan=False))
print('Output:',OUT)


RUN=re.compile(r'fold([0-9]+)_seed([0-9]+)\.json$')
def safe_rel(name):
    p=PurePosixPath(name)
    require(not p.is_absolute() and '..' not in p.parts, f'Unsafe artifact path: {name}')
    return str(p)
class Source:
    def __init__(self,root,archive=None,members=None):
        self.root=root; self.archive=archive; self.members=members
    def __str__(self): return str(self.archive)+'::'+str(self.root) if self.archive else str(self.root)
    def exists(self,name):
        name=safe_rel(name)
        return str(self.root/name) in self.members if self.archive else (self.root/name).is_file()
    def read(self,name):
        name=safe_rel(name)
        if self.archive:
            with zipfile.ZipFile(self.archive) as z: return z.read(str(self.root/name))
        return (self.root/name).read_bytes()
    def digest(self,name):
        name=safe_rel(name); h=hashlib.sha256()
        if self.archive:
            with zipfile.ZipFile(self.archive) as z, z.open(str(self.root/name)) as f:
                for b in iter(lambda:f.read(1024*1024),b''): h.update(b)
        else:
            with (self.root/name).open('rb') as f:
                for b in iter(lambda:f.read(1024*1024),b''): h.update(b)
        return h.hexdigest()
    def table(self,name): return pd.read_csv(io.BytesIO(self.read(name)),dtype={'writer_id':str,'filename':str})
def discover():
    for p in sorted(INPUT.rglob('fold*_seed*.json')):
        if p.parent.name=='runs' and RUN.fullmatch(p.name): yield Source(p.parent.parent),p.name
    for p in sorted(INPUT.rglob('*')):
        if not p.is_file() or p.suffix.lower()!='.zip': continue
        with zipfile.ZipFile(p) as z:
            names=[i.filename for i in z.infolist() if not i.is_dir()]
            require(len(names)==len(set(names)),f'Duplicate ZIP members: {p}')
            members=set(names)
        for name in sorted(members):
            q=PurePosixPath(name)
            if q.parent.name=='runs' and RUN.fullmatch(q.name): yield Source(q.parent.parent,p,members),q.name
required_manifests=['ahawp_regular18_image_manifest.csv','ahawp_regular18_writer_partition_manifest.csv','ahawp_regular18_outer_writer_folds.csv','image_sha256.csv']
selected={}; encountered={}; protocol_bytes={}; protocol_by_fold={}
audit=[]; artifact_audit=[]; errors=[]
for source,name in discover():
    key=tuple(map(int,RUN.fullmatch(name).groups()))
    if key not in EXPECTED: continue
    f,s=key; stem=f'fold{f}_seed{s}'
    row={'fold':f,'seed':s,'source':str(source),'status':'pending'}
    audit.append(row)
    try:
        raw=source.read('runs/'+name); rec=json.loads(raw)
        require((rec['fold'],rec['seed'])==key and rec['revision']==REVISION and rec['task']=='AHAWP Regular18 writer-disjoint classification',f'Wrong task/revision {key}')
        require(rec['gate_tau']==.5,f'Wrong gate threshold {key}')
        h=sha(raw); row['run_json_sha256']=h
        if key in encountered: require(encountered[key]==h,f'Conflicting run JSON {key}')
        encountered[key]=h
        declared=rec['artifact_sha256']
        core=[f'predictions/{stem}_clean_predictions.csv',f'runs/{stem}_stress.csv',f'runs/{stem}_behavior.csv',f'partitions/{stem}_gate_groups.csv']
        require(set(core)<=set(declared),f'Missing core hashes {key}')
        require(bool(declared),f'No artifact hashes {key}')
        missing=[p for p in declared if not source.exists(p)]
        for p,digest in sorted(declared.items()):
            if not source.exists(p): continue
            actual=source.digest(p)
            artifact_audit.append({'fold':f,'seed':s,'source':str(source),'artifact':p,'expected':digest,'actual':actual,'match':actual==digest})
            require(actual==digest,f'Artifact SHA-256 mismatch: {key} {p}')
        if not source.exists('protocol_manifest.json'): missing.append('protocol_manifest.json')
        if missing:
            row['status']='incomplete';row['missing']='; '.join(missing);continue
        pr_raw=source.read('protocol_manifest.json'); pr=json.loads(pr_raw)
        require(pr['revision']==REVISION and pr['fold']==f and pr['seeds']==SEEDS,f'Protocol mismatch {key}')
        require(pr['config_hash']==rec['config_hash'],f'Config hash mismatch {key}')
        require(pr['config_hash']==sha(json.dumps({'revision':REVISION,'manifests':pr['manifest_hashes'],'config':pr['config']},sort_keys=True).encode()),f'Config hash invalid {key}')
        require(set(required_manifests)<=set(pr['manifest_hashes']),f'Missing manifest hashes {key}')
        if f in protocol_bytes: require(protocol_bytes[f]==pr_raw,f'Conflicting protocol manifest fold {f}')
        else: protocol_bytes[f]=pr_raw
        protocol_by_fold[f]=pr
        missing=[p for p in pr['manifest_hashes'] if not source.exists('partitions/'+p)]
        if missing:
            row['status']='incomplete_manifest';row['missing']='; '.join(missing);continue
        for p,digest in pr['manifest_hashes'].items():
            require(source.digest('partitions/'+p)==digest,f'Manifest hash mismatch {key}: {p}')
        if key in selected: row['status']='identical_duplicate'
        else: selected[key]=(source,rec);row['status']='selected'
    except Exception as e:
        row['status']='error';row['error']=str(e);errors.append(f'{key}: {source}: {e}')
save(pd.DataFrame(audit),'input_audit')
pd.DataFrame(artifact_audit).to_csv(OUT/'artifact_sha256_audit.csv',index=False)
missing=sorted(EXPECTED-set(selected))
jwrite('input_status.json',{'unique_complete_runs':len(selected),'missing':missing,'errors':errors,'duplicate_count':sum(r['status']=='identical_duplicate' for r in audit)})
require(not errors and not missing,f'Input blocked. Missing={missing}, errors={errors}. See audit.')
require(len({p['config_hash'] for p in protocol_by_fold.values()})==1,'Different frozen protocol configurations across folds')
print('40 complete runs; all declared artifact and CSV manifest hashes verified')


source0=selected[(1,42)][0]
P='partitions/'
im=source0.table(P+required_manifests[0])
part=source0.table(P+required_manifests[1])
outer=source0.table(P+required_manifests[2])
ih=source0.table(P+required_manifests[3])
require(im.variation_name.str.casefold().eq('regular').all(),'Non-Regular data')
im['class_label']=im.class_label.str.casefold()
classes=sorted(im.class_label.unique());im['label']=im.class_label.map({c:i for i,c in enumerate(classes)})
require(len(im)==N_IMAGES and im.filename.is_unique and im.writer_id.nunique()==N_WRITERS and len(classes)==N_CLASSES,'Wrong manifest dimensions')
require(ih.filename.is_unique and set(ih.filename)==set(im.filename) and ih.sha256.str.fullmatch('[a-fA-F0-9]{64}').all(),'Invalid image hash manifest')
require(set(part.outer_fold)==set(FOLDS),'Wrong outer folds')
require(outer.writer_id.is_unique and set(outer.writer_id)==set(im.writer_id),'Invalid outer manifest')
require(set(zip(outer.writer_id,outer.outer_test_fold))==set(zip(part.loc[part.partition=='test','writer_id'],part.loc[part.partition=='test','outer_fold'])),'Outer split mismatch')
parts={}; partition_rows=[]
for f in FOLDS:
    q=part[part.outer_fold==f]
    require(q.writer_id.is_unique and set(q.writer_id)==set(im.writer_id),f'Writer overlap/missing IDs fold {f}')
    require(set(q.partition)=={'train','validation','gate_holdout','test'},f'Wrong partitions fold {f}')
    for role,z in q.groupby('partition'):
        sub=im[im.writer_id.isin(z.writer_id)]
        require(set(sub.label)==set(LABELS),f'Class coverage {f} {role}')
        parts[f,role]=sub
        partition_rows.append({'fold':f,'partition':role,'writers':len(z),'images':len(sub)})
save(pd.DataFrame(partition_rows),'writer_partition_audit')
for p in protocol_by_fold[1]['manifest_hashes']:
    (OUT/PurePosixPath(p).name).write_bytes(source0.read(P+p))
for f,raw in protocol_bytes.items(): (OUT/f'fold{f}_protocol_manifest.json').write_bytes(raw)
if source0.exists(P+'ahawp_regular18_protocol.json'):
    (OUT/'ahawp_regular18_protocol.json').write_bytes(source0.read(P+'ahawp_regular18_protocol.json'))
clean=[];stress=[];behavior=[];cert=[];gates=[];runrows=[];gate_details=[]
def sample_alignment(df,ref,context,label=False):
    require(df.filename.is_unique and set(df.filename)==set(ref.filename),f'Image mismatch {context}')
    q=df.merge(ref[['filename','writer_id','label']],on='filename',suffixes=('','_expected'),validate='one_to_one')
    require(q.writer_id.eq(q.writer_id_expected).all(),f'Writer mismatch {context}')
    if label: require(q.true_label.eq(q.label).all(),f'Label mismatch {context}')
def counts_check(z,context):
    require((z.accepted==z.beneficial_corrections+z.harmful_interventions+z.neutral_accepted).all(),f'Intervention counts {context}')
    require((z.net_corrections==z.beneficial_corrections-z.harmful_interventions).all(),f'Net counts {context}')
    require(np.allclose(z.intervention_rate,z.accepted/z.n_examples),f'Intervention rate {context}')
    require(np.allclose(z.final_accuracy-z.anchor_accuracy,z.net_corrections/z.n_examples),f'Accuracy difference {context}')
for (f,s),(source,r) in sorted(selected.items()):
    stem=f'fold{f}_seed{s}'; context=(f,s)
    z=source.table(f'predictions/{stem}_clean_predictions.csv')
    sample_alignment(z,parts[f,'test'],context,True)
    for role,k in [('train','train'),('validation','validation'),('gate_holdout','gate'),('test','test')]:
        require(r[f'n_{k}_writers']==parts[f,role].writer_id.nunique() and r[f'n_{k}_images']==len(parts[f,role]),f'Run counts mismatch {context} {role}')
    for col in ['true_label','anchor_pred','g_hspain_pred','ungated_pred']: require(z[col].isin(LABELS).all(),f'Invalid labels {context} {col}')
    require(z.intervened.isin([0,1]).all(),f'Bad gate mask {context}')
    m=z.intervened.astype(bool); y=z.true_label; a=z.anchor_pred; g=z.g_hspain_pred; u=z.ungated_pred
    require(np.array_equal(g,np.where(m,u,a)),f'Fallback prediction mismatch {context}')
    b=int((m&(a!=y)&(g==y)).sum());h=int((m&(a==y)&(g!=y)).sum())
    d={'accepted':int(m.sum()),'beneficial_corrections':b,'harmful_interventions':h,'neutral_accepted':int(m.sum())-b-h,'net_corrections':b-h,'n_examples':len(z),'changed_prediction':int((a!=g).sum()),'possible_benefits':int(((a!=y)&(u==y)).sum()),'intervention_rate':float(m.mean())}
    for k,v in d.items(): require(np.isclose(r['clean'][k],v,rtol=0,atol=1e-10),f'Clean record mismatch {context}: {k}')
    for method,pred in [('anchor',a),('g_hspain',g),('ungated',u)]:
        for metric,fn in [('accuracy',accuracy_score),('macro_f1',lambda y,p:f1_score(y,p,labels=LABELS,average='macro',zero_division=0))]:
            require(np.isclose(r['clean'][method][metric],fn(y,pred),atol=1e-10,rtol=0),f'Metric mismatch {context} {method} {metric}')
    gate=source.table(f'partitions/{stem}_gate_groups.csv')
    sample_alignment(gate,parts[f,'gate_holdout'],context)
    roles=set(gate.role); diag=r['gate_diagnostics']
    require(gate.benefit_group.isin([0,1]).all(),f'Bad benefit groups {context}')
    require(diag['gate_fit_cal_group_overlap']==0 and diag['unique_source_images']==len(gate) and diag['positive_source_images']==int(gate.benefit_group.sum()),f'Gate diagnostic mismatch {context}')
    require((roles=={'fit','cal'} and diag['gate_split_mode']=='source_group_stratified' and gate.groupby('role').benefit_group.sum().gt(0).all()) or (roles=={'insufficient_groups_reject_all'} and diag['gate_split_mode']=='insufficient_groups_reject_all' and m.sum()==0),f'Invalid gate groups {context}')
    gate_details.append(gate.assign(fold=f,seed=s))
    gates.append({'fold':f,'seed':s,'mode':diag['gate_split_mode'],'fit':int((gate.role=='fit').sum()),'cal':int((gate.role=='cal').sum()),'positive_source_images':int(gate.benefit_group.sum()),'source_overlap':0})
    st=source.table(f'runs/{stem}_stress.csv');be=source.table(f'runs/{stem}_behavior.csv')
    keys=['family','severity','draw']
    combos={(fam,sev,draw) for fam,n in STRESS_DRAWS.items() for sev in SEVERITIES for draw in range(n)}
    require(len(st)==156 and set(st.variant)==set(VARIANTS),f'Stress dimensions {context}')
    for tab in [st,be]: require(tab.fold.eq(f).all() and tab.seed.eq(s).all(),f'Stress IDs {context}')
    for v,tv in st.groupby('variant'):
        require(len(tv)==52 and set(map(tuple,tv[keys].values))==combos,f'Stress grid {context} {v}')
    require(len(be)==52 and set(map(tuple,be[keys].values))==combos and be.n_examples.eq(len(z)).all() and be.gate_tau.eq(.5).all(),f'Behavior grid {context}')
    counts_check(be,context)
    require(np.isfinite(st[['retention','clean_macro_f1','stress_macro_f1']]).all().all() and np.allclose(st.retention,st.stress_macro_f1/st.clean_macro_f1),f'Invalid retention {context}')
    require(r['anchor_fingerprint_unchanged'] is True,f'Anchor changed {context}')
    c=r['exact_planar_certification']; require(c['pass']==(c['prediction_flip_rate']==0 and c['gate_decision_flip_rate']==0),f'Certificate mismatch {context}')
    cert.append({'fold':f,'seed':s,**{k:v for k,v in c.items() if k!='synthetic_dyadic_checks'},'anchor_unchanged':r['anchor_fingerprint_unchanged']})
    runrows.append({'fold':f,'seed':s,**d,'anchor_macro_f1':r['clean']['anchor']['macro_f1'],'g_hspain_macro_f1':r['clean']['g_hspain']['macro_f1'],'ungated_macro_f1':r['clean']['ungated']['macro_f1']})
    z['fold']=f;z['seed']=s;clean.append(z);stress.append(st);behavior.append(be)
    (OUT/f'{stem}_run.json').write_bytes(source.read(f'runs/{stem}.json'))
clean=pd.concat(clean,ignore_index=True);stress=pd.concat(stress,ignore_index=True);behavior=pd.concat(behavior,ignore_index=True)
runs=pd.DataFrame(runrows);cert=pd.DataFrame(cert)
for s,z in clean.groupby('seed'): sample_alignment(z,im,s,True)
save(runs,'clean_fold_seed');save(pd.DataFrame(gates),'gate_group_audit');save(cert,'numerical_certification')
pd.concat(gate_details,ignore_index=True).to_csv(OUT/'gate_group_assignments.csv',index=False)
clean.to_csv(OUT/'clean_oof_predictions.csv',index=False);stress.to_csv(OUT/'stress_all.csv',index=False);behavior.to_csv(OUT/'stress_behavior_all.csv',index=False)
print('All OOF samples, writer partitions, gate groups and clean results verified.')


rows=[]
for s,z in clean.groupby('seed'):
    for v,col in [(A,'anchor_pred'),(G,'g_hspain_pred'),(U,'ungated_pred')]:
        rows.append({'seed':s,'variant':v,'accuracy':accuracy_score(z.true_label,z[col]),'macro_f1':f1_score(z.true_label,z[col],labels=LABELS,average='macro',zero_division=0),'balanced_accuracy':balanced_accuracy_score(z.true_label,z[col])})
oof=pd.DataFrame(rows);save(oof,'clean_seed_oof')
sev=stress.groupby(['fold','seed','variant','family','severity'],as_index=False).retention.mean()
rows=[]
for (f,s,v,fam),z in sev.groupby(['fold','seed','variant','family']):
    z=z.sort_values('severity'); x=np.r_[0.,z.severity]; y=np.r_[1.,z.retention]
    auc=np.trapezoid(y,x) if hasattr(np,'trapezoid') else np.trapz(y,x)
    rows.append({'fold':f,'seed':s,'variant':v,'family':fam,'retention_auc':auc})
auc=pd.DataFrame(rows);save(auc,'retention_auc_family')
foldscore=auc.groupby(['fold','seed','variant']).retention_auc.agg(mean_auc='mean',worst_auc='min').reset_index()
seedscore=foldscore.groupby(['seed','variant'],as_index=False)[['mean_auc','worst_auc']].mean()
save(foldscore,'retention_auc_fold_seed');save(seedscore,'retention_auc_seed')
family=auc.groupby(['seed','family','variant'],as_index=False).retention_auc.mean()
fw=family.pivot(index=['seed','family'],columns='variant',values='retention_auc').reset_index()
fw['delta_vs_anchor']=fw[G]-fw[A];fw['delta_vs_ungated']=fw[G]-fw[U]
save(fw,'retention_family_seed_deltas')
save(foldscore.groupby('variant',as_index=False).agg(mean_auc_mean=('mean_auc','mean'),mean_auc_sd=('mean_auc','std'),worst_auc_mean=('worst_auc','mean'),worst_auc_sd=('worst_auc','std')),'retention_descriptive_40_runs')


def signed_tests(d):
    d=np.asarray(d,float);nz=d[np.abs(d)>1e-12]
    if len(nz)==0:return 1.,1.
    signs=np.array(list(itertools.product([-1,1],repeat=len(nz))))
    ranks=rankdata(abs(nz)); observed=abs(np.sign(nz)@ranks)
    p_rank=np.mean(abs(signs@ranks)>=observed-1e-12)
    p_mean=np.mean(abs(signs@abs(nz))>=abs(nz.sum())-1e-12)
    return float(p_rank),float(p_mean)
def paired(table,metric,ref):
    w=table.pivot(index='seed',columns='variant',values=metric).reindex(SEEDS)
    require(w.notna().all().all(),f'Missing seed pairs {metric}')
    d=(w[G]-w[ref]).to_numpy(); d[abs(d)<1e-12]=0
    n=len(d);sd=d.std(ddof=1);mean=d.mean();margin=t.ppf(.975,n-1)*sd/np.sqrt(n)
    p,p_mean=signed_tests(d)
    return {'metric':metric,'reference':ref,'n_seeds':n,'reference_mean':w[ref].mean(),'g_hspain_mean':w[G].mean(),'reference_sd':w[ref].std(ddof=1),'g_hspain_sd':w[G].std(ddof=1),'mean_delta':mean,'ci95_t_low':mean-margin,'ci95_t_high':mean+margin,'paired_dz':mean/sd if sd else np.nan,'wins':int((d>0).sum()),'ties':int((d==0).sum()),'losses':int((d<0).sum()),'p_exact_signed_rank':p,'p_exact_mean_signflip':p_mean}, pd.DataFrame({'seed':SEEDS,'metric':metric,'reference':ref,'delta':d})
stats=[];deltas=[]
for table,metrics in [(oof,['accuracy','macro_f1','balanced_accuracy']),(seedscore,['mean_auc','worst_auc'])]:
    for metric in metrics:
        for ref in [A,U]:
            r,d=paired(table,metric,ref);stats.append(r);deltas.append(d)
stats=pd.DataFrame(stats)
p=stats.p_exact_signed_rank.to_numpy();order=np.argsort(p);adjust=np.empty(len(p))
adjust[order]=np.minimum(1,np.maximum.accumulate(p[order]*(len(p)-np.arange(len(p)))))
stats['p_holm_signed_rank']=adjust
stats['interpretation']='exploratory; seed dependence on shared writers'
save(stats,'paired_statistics');save(pd.concat(deltas),'paired_seed_deltas')


writers=sorted(im.writer_id.unique()); wi={w:i for i,w in enumerate(writers)}
CM={}
for s,z in clean.groupby('seed'):
    for v,col in [(A,'anchor_pred'),(G,'g_hspain_pred'),(U,'ungated_pred')]:
        mat=np.zeros((N_WRITERS,N_CLASSES,N_CLASSES),dtype=np.int64)
        np.add.at(mat,(z.writer_id.map(wi).to_numpy(),z.true_label.to_numpy(),z[col].to_numpy()),1)
        CM[s,v]=mat.reshape(N_WRITERS,-1)
def boot_f1(weights,mat):
    cm=(weights@mat).reshape(-1,N_CLASSES,N_CLASSES)
    diag=np.diagonal(cm,axis1=1,axis2=2); den=cm.sum(axis=1)+cm.sum(axis=2)
    return np.divide(2*diag,den,out=np.zeros_like(diag,dtype=float),where=den!=0).mean(axis=1)
def weights(seed):
    rng=np.random.default_rng(seed); draws=rng.integers(0,N_WRITERS,size=(BOOT,N_WRITERS))
    return np.array([np.bincount(x,minlength=N_WRITERS) for x in draws],dtype=np.int64)
def interval(d):
    return {'bootstrap_mean':float(d.mean()),'ci95_low':float(np.quantile(d,.025)),'ci95_high':float(np.quantile(d,.975)),'n_boot':BOOT,'n_writers':N_WRITERS}
bootrows=[]
jointw=weights(20261112)
for ref in [A,U]:
    for s in SEEDS:
        w=weights(20261112+s)
        diff=boot_f1(w,CM[s,G])-boot_f1(w,CM[s,ref])
        bootrows.append({'seed':str(s),'reference':ref,**interval(diff)})
    diff=np.mean([boot_f1(jointw,CM[s,G])-boot_f1(jointw,CM[s,ref]) for s in SEEDS],axis=0)
    bootrows.append({'seed':'joint_mean_8','reference':ref,**interval(diff)})
save(pd.DataFrame(bootrows),'writer_bootstrap')


count_cols=['n_examples','accepted','beneficial_corrections','harmful_interventions','neutral_accepted','net_corrections','possible_benefits','changed_prediction']
def summarize_counts(df,group=None):
    q=df.groupby(group,as_index=False)[count_cols].sum() if group else pd.DataFrame([df[count_cols].sum()])
    q['acceptance_rate']=q.accepted/q.n_examples
    q['beneficial_fraction_accepted']=q.beneficial_corrections/q.accepted.replace(0,np.nan)
    q['harmful_fraction_accepted']=q.harmful_interventions/q.accepted.replace(0,np.nan)
    q['benefit_capture_rate']=q.beneficial_corrections/q.possible_benefits.replace(0,np.nan)
    return q
save(summarize_counts(runs),'clean_interventions_total')
save(summarize_counts(runs,['seed']),'clean_interventions_seed')
save(summarize_counts(behavior,['family','severity']),'stress_interventions_family_severity')
save(summarize_counts(behavior),'stress_interventions_total')
save(cert.groupby('fold',as_index=False).agg(runs=('pass','size'),passes=('pass','sum'),max_logit_dev=('logit_max_dev','max'),max_prob_dev=('prob_max_dev','max'),max_gate_dev=('gate_score_max_dev','max')),'certification_summary')
for metric in ['macro_f1','mean_auc','worst_auc']:
    d=pd.concat(deltas);d=d[(d.metric==metric)&(d.reference==A)]
    fig,ax=plt.subplots(figsize=(8,4));ax.bar(d.seed.astype(str),100*d.delta);ax.axhline(0,color='black',lw=.8);ax.set(ylabel='G-HSPAIN − anchor (percentage points)',xlabel='Seed',title=metric);fig.tight_layout();fig.savefig(OUT/f'{metric}_paired.png',dpi=200);plt.show();plt.close(fig)


status={'revision':REVISION,'runs':len(selected),'unique_images':N_IMAGES,'writers':N_WRITERS,'forms':N_CLASSES,'seeds':SEEDS,'folds':FOLDS,'discrete_planar_passes':int(cert['pass'].sum()),'all_declared_artifacts_verified':True,'writer_partition_and_oof_alignment_verified':True,'source_image_bytes_reverified_here':False,'statistics':'exploratory','no_retraining':True}
jwrite('final_status.json',status)
archive=shutil.make_archive(str(OUT),'zip',root_dir=OUT)
print(json.dumps(status,indent=2))
print('DOWNLOAD:',archive)
