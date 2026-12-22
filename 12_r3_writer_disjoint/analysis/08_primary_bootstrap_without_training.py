import io, json, hashlib, itertools, zipfile, tempfile, shutil
from pathlib import Path, PurePosixPath
import numpy as np
import pandas as pd
from scipy.stats import rankdata
from sklearn.metrics import f1_score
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
OUT=Path(tempfile.mkdtemp(prefix='AHAWP_R3_PRIMARY_',dir=BASE))
SEEDS=[42,123,2026,7,999,314,777,2024]
FILES=['final_status.json','clean_oof_predictions.csv','clean_seed_oof.csv','ahawp_regular18_image_manifest.csv','ahawp_regular18_outer_writer_folds.csv']
def require(ok,msg):
    if not ok:raise RuntimeError(msg)
def sha(b):return hashlib.sha256(b).hexdigest()
copies=[]
for p in sorted(INPUT.rglob('final_status.json')):
    if all((p.parent/f).is_file() for f in FILES):
        copies.append((str(p.parent),{f:(p.parent/f).read_bytes() for f in FILES}))
for p in sorted(INPUT.rglob('*.zip')):
    with zipfile.ZipFile(p) as z:
        names=z.namelist(); require(len(names)==len(set(names)),f'Duplicate ZIP members: {p}')
        for name in names:
            q=PurePosixPath(name)
            if q.name!='final_status.json':continue
            paths={f:str(q.parent/f) for f in FILES}
            if all(v in names for v in paths.values()):
                copies.append((str(p)+'::'+str(q.parent),{f:z.read(v) for f,v in paths.items()}))
require(bool(copies),'Attach the completed Notebook 07 output or its exported ZIP.')
source,files=copies[0]
hashes={f:sha(b) for f,b in files.items()}
for name,b in copies[1:]:
    require({f:sha(x) for f,x in b.items()}==hashes,f'Conflicting completed results: {name}')
status=json.loads(files['final_status.json'])
require(status['revision']=='R3-grouped-v1' and status['runs']==40 and status['unique_images']==14740 and status['writers']==82 and status['forms']==18 and status['seeds']==SEEDS and status['all_declared_artifacts_verified'] and status['writer_partition_and_oof_alignment_verified'],'Invalid Notebook 07 status')
def table(f):return pd.read_csv(io.BytesIO(files[f]),dtype={'writer_id':str,'filename':str})
clean=table('clean_oof_predictions.csv');m=table('ahawp_regular18_image_manifest.csv');outer=table('ahawp_regular18_outer_writer_folds.csv')
classes=sorted(m.class_label.str.casefold().unique());m['label']=m.class_label.str.casefold().map({c:i for i,c in enumerate(classes)})
require(len(classes)==18 and len(m)==14740 and m.filename.is_unique and m.writer_id.nunique()==82 and m.variation_name.str.casefold().eq('regular').all(),'Wrong manifest')
require(outer.writer_id.is_unique and set(outer.writer_id)==set(m.writer_id) and set(outer.outer_test_fold)==set(range(1,6)),'Wrong outer manifest')
m=m.merge(outer[['writer_id','outer_test_fold']],on='writer_id',validate='many_to_one')
require(len(clean)==14740*8 and set(clean.seed)==set(SEEDS),'Wrong clean OOF count')
for s,z in clean.groupby('seed'):
    require(z.filename.is_unique and set(z.filename)==set(m.filename),f'Incomplete sample alignment {s}')
    q=z.merge(m[['filename','writer_id','label','outer_test_fold']],on='filename',suffixes=('','_expected'),validate='one_to_one')
    require(q.writer_id.eq(q.writer_id_expected).all() and q.true_label.eq(q.label).all() and q.fold.eq(q.outer_test_fold).all(),f'Writer/class/fold mismatch {s}')
    for c in ['anchor_pred','g_hspain_pred']:require(z[c].isin(range(18)).all(),f'Invalid predictions {s}')
print('Input verified:',source, 'identical copies:',len(copies)-1)


# Exact frozen R3 primary calculation, using sufficient class counts.
writers=sorted(m.writer_id.unique()); mat=np.zeros((len(writers),len(SEEDS),2,3,18),dtype=np.float64)
groups=clean.groupby(['writer_id','seed'])
for wi,w in enumerate(writers):
    for si,seed in enumerate(SEEDS):
        z=groups.get_group((w,seed))
        y=z.true_label.to_numpy(int)
        for mi,c in enumerate(['anchor_pred','g_hspain_pred']):
            p=z[c].to_numpy(int)
            mat[wi,si,mi,0]=np.bincount(y,minlength=18)
            mat[wi,si,mi,1]=np.bincount(p,minlength=18)
            mat[wi,si,mi,2]=np.bincount(y[y==p],minlength=18)
def weighted_f1(w):
    x=(w@mat.reshape(len(writers),-1)).reshape(-1,len(SEEDS),2,3,18)
    den=x[:,:,:,0]+x[:,:,:,1]
    return np.divide(2*x[:,:,:,2],den,out=np.zeros_like(den),where=den>0).mean(-1)
rng=np.random.default_rng(20261112);boot=[]
for _ in range(100):
    w=rng.multinomial(len(writers),np.full(len(writers),1/len(writers)),size=500)
    v=weighted_f1(w)
    boot.extend((v[:,:,1]-v[:,:,0]).mean(1).tolist())
point=weighted_f1(np.ones((1,len(writers))))[0]
rows=[]
for s,z in clean.groupby('seed'):
    for v,c in [('LaplacianNorm-CNN','anchor_pred'),('G-HSPAIN','g_hspain_pred')]:
        rows.append({'seed':s,'variant':v,'macro_f1':f1_score(z.true_label,z[c],labels=np.arange(18),average='macro',zero_division=0)})
oof=pd.DataFrame(rows)
saved=table('clean_seed_oof.csv')
check=oof.merge(saved[['seed','variant','macro_f1']],on=['seed','variant'],suffixes=('','_saved'),validate='one_to_one')
require(len(check)==16 and np.allclose(check.macro_f1,check.macro_f1_saved,rtol=0,atol=1e-12),'Saved OOF metric mismatch')
paired=oof.pivot(index='seed',columns='variant',values='macro_f1')
d=(paired['G-HSPAIN']-paired['LaplacianNorm-CNN']).to_numpy()
require(np.isclose(point[:,1].mean()-point[:,0].mean(),d.mean(),atol=1e-12,rtol=0),'Bootstrap point mismatch')
nz=d[np.abs(d)>1e-15]
if len(nz):
    ranks=rankdata(abs(nz));observed=abs(np.dot(np.sign(nz),ranks))
    p=float(np.mean([abs(np.dot(s,ranks))>=observed-1e-12 for s in itertools.product([-1,1],repeat=len(nz))]))
else:p=1.
primary={'endpoint':'mean of eight seed-specific pooled OOF macro-F1 differences','delta':float(d.mean()),'writer_cluster_ci95':np.quantile(boot,[.025,.975]).tolist(),'n_writers':82,'n_seeds':8,'bootstrap_draws':50000,'condition':'fixed fitted models; does not include repeated training or fold dependence uncertainty','seed_signed_rank_descriptive_p':p,'wins':int((d>0).sum()),'losses':int((d<0).sum()),'ties':int((d==0).sum()),'confirmatory_superiority_claim':False}
(OUT/'primary_writer_bootstrap.json').write_text(json.dumps(primary,indent=2))
(OUT/'source_sha256.json').write_text(json.dumps({'source':source,'files':hashes},indent=2))
pd.DataFrame({'bootstrap_delta':boot}).to_csv(OUT/'primary_bootstrap_draws.csv',index=False)
oof.to_csv(OUT/'primary_seed_oof.csv',index=False)
archive=shutil.make_archive(str(OUT),'zip',root_dir=OUT)
print(json.dumps(primary,indent=2))
print('Download:',archive)
