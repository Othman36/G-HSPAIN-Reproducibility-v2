"""Collect already-executed Kaggle outputs. Never train, infer, load checkpoints,
or manufacture prediction records. The optional 07/08 originals are checked when
available. Use original fold archives/directories only; fail on conflicting bytes.
"""
import argparse, contextlib, csv, hashlib, io, itertools, json, re, stat
from pathlib import Path, PurePosixPath
import zipfile

P=Path(__file__).resolve().parents[1]
SEEDS=[42,123,2026,7,999,314,777,2024]
FOLDS=range(1,6)
def require(b,msg):
    if not b: raise RuntimeError(msg)
def sha(b): return hashlib.sha256(b).hexdigest()
def streamhash(f):
    h=hashlib.sha256()
    for b in iter(lambda:f.read(1024*1024),b''): h.update(b)
    return h.hexdigest()
def filehash(p):
    with p.open('rb') as f:return streamhash(f)
def safe(name):
    q=PurePosixPath(name)
    require(not q.is_absolute() and '..' not in q.parts and '\\' not in name and ':' not in name and q.parts and str(q)==name.rstrip('/'),'Unsafe member '+name)
    return str(q)
def jread(b):return json.loads(b.decode('utf-8'))
def csvrows(b):return list(csv.DictReader(io.StringIO(b.decode('utf-8-sig'))))
class Source:
    def __init__(self,path,archive_prefix=None):
        self.p=Path(path)
        self.prefix=archive_prefix
        if self.prefix is not None:
            with zipfile.ZipFile(self.p) as z:
                names=[i.filename for i in z.infolist() if not i.is_dir()]
                require(len(names)==len(set(names)),f'Duplicate members: {self.p}')
                for name in names: safe(name)
                prefix='' if self.prefix=='' else self.prefix+'/'
                self.names=sorted(n[len(prefix):] for n in names if n.startswith(prefix))
                require(all(not stat.S_ISLNK(i.external_attr>>16) for i in z.infolist()),f'Symlink member: {self.p}')
        else:
            self.names=[]
            for q in self.p.rglob('*'):
                require(not q.is_symlink(),f'Symlink in source: {q}')
                if q.is_file():self.names.append(safe(q.relative_to(self.p).as_posix()))
            self.names.sort()
        require(len(self.names)==len(set(self.names)),'Duplicate relative files')
        self.name_set=set(self.names)
        self.hashes={}
    @contextlib.contextmanager
    def open(self,name):
        require(safe(name) in self.name_set, f'Missing {name}: {self}')
        if self.prefix is None:
            with (self.p/name).open('rb') as f:yield f
        else:
            with zipfile.ZipFile(self.p) as z,z.open((self.prefix+'/' if self.prefix else '')+name) as f:yield f
    def read(self,name):
        with self.open(name) as f:return f.read()
    def digest(self,name):
        if name not in self.hashes:
            with self.open(name) as f:self.hashes[name]=streamhash(f)
        return self.hashes[name]
    def json(self,n):return jread(self.read(n))
    def __str__(self):return str(self.p)+(('::'+self.prefix) if self.prefix is not None else '')
    def materialize_zip(self,dst):
        if self.prefix is not None:
            # Preserve original ZIP file bytes, including its original directory prefix.
            with self.p.open('rb') as src,dst.open('wb') as out:
                import shutil;shutil.copyfileobj(src,out,length=1024*1024)
        else:
            with zipfile.ZipFile(dst,'w',zipfile.ZIP_DEFLATED,compresslevel=6,allowZip64=True) as z:
                for n in self.names:z.write(self.p/n,n)
def load_ref(ref):
    rows=json.loads((ref/'40_fold_seed_stdout_records.json').read_text())
    logs={(x['fold'],x['seed']):x for x in rows}
    prefixes={(int(x['fold']),int(x['seed'])):x['sha256_prefix_displayed'] for x in csvrows((ref/'40_original_run_json_sha256_prefixes.csv').read_bytes())}
    require(set(logs)==set(prefixes)==set(itertools.product(FOLDS,SEEDS)),'Invalid embedded reference')
    return logs,prefixes,json.loads((ref/'source_configuration_reconstructed_from_frozen_inputs.json').read_text()),json.loads((ref/'primary_50000_printed_exact.json').read_text())
def select_equal(candidates,key):
    require(candidates,'No candidates for '+str(key))
    # Compare all relative files, not ZIP container timestamps. Never merge distinct outputs.
    first=candidates[0]; ref={n:first.digest(n) for n in first.names}
    for candidate in candidates[1:]:
        require(set(candidate.names)==set(ref),f'Conflicting file inventory for {key}: {first} vs {candidate}')
        require(all(candidate.digest(n)==v for n,v in ref.items()),f'Conflicting result bytes for {key}: {first} vs {candidate}')
    # Prefer the original ZIP over a repackaged direct tree.
    chosen=next((x for x in candidates if x.prefix is not None),first)
    return chosen
def candidate_sources(inp):
    markers={'protocol_manifest.json','final_status.json','primary_writer_bootstrap.json'}
    for marker in sorted(markers):
        for f in sorted(inp.rglob(marker)):
            if f.is_file() and not f.is_symlink():yield Source(f.parent),marker
    for p in sorted(inp.rglob('*.zip')):
        if not p.is_file():continue
        with zipfile.ZipFile(p) as z:
            hits=[(PurePosixPath(n).parent.as_posix(),PurePosixPath(n).name) for n in z.namelist() if not n.endswith('/') and PurePosixPath(n).name in markers]
        for pre,marker in hits:yield Source(p,'' if pre=='.' else pre),marker
def check_fold(src,logs,prefixes,config):
    pr=src.json('protocol_manifest.json')
    if pr.get('revision')!='R3-grouped-v1':return None
    f=pr.get('fold');require(f in FOLDS and pr['seeds']==SEEDS,'Unexpected R3 protocol')
    require(pr['config']==config['config'],'Frozen configuration mismatch')
    require(pr['config_hash']==sha(json.dumps({'revision':pr['revision'],'manifests':pr['manifest_hashes'],'config':pr['config']},sort_keys=True).encode()),'Invalid run config hash')
    for name,h in config['manifest_hashes'].items():require(pr['manifest_hashes'].get(name)==h,'Frozen manifest mismatch: '+name)
    for name,h in pr['manifest_hashes'].items():require(src.digest('partitions/'+safe(name))==h,'Input manifest bytes mismatch '+name)
    runhashes={}
    for s in SEEDS:
        stem=f'fold{f}_seed{s}';name='runs/'+stem+'.json'
        if name not in src.name_set:continue
        raw=src.read(name); r=jread(raw); h=sha(raw)
        require(h.startswith(prefixes[(f,s)]),f'Not the original Notebook 07 run JSON: {stem}')
        require(r['fold']==f and r['seed']==s and r['revision']=='R3-grouped-v1' and r['config_hash']==pr['config_hash'] and r['gate_tau']==0.5,'Run metadata mismatch '+stem)
        require(r['clean']==logs[(f,s)]['clean_printed'] and r['exact_planar_certification']==logs[(f,s)]['numerical_certification_printed'],'Original stdout disagrees '+stem)
        needed={f'predictions/{stem}_clean_predictions.csv',f'runs/{stem}_stress.csv',f'runs/{stem}_behavior.csv',f'partitions/{stem}_gate_groups.csv',*[f'checkpoints/{stem}_{k}.pt' for k in ('anchor','proposal','gate')]}
        require(needed<=set(r['artifact_sha256']),f'Missing required artifact declarations {stem}')
        for n,d in r['artifact_sha256'].items():
            require(re.fullmatch(r'[a-f0-9]{64}',d) is not None and src.digest(safe(n))==d,'Artifact hash mismatch '+n)
        runhashes[(f,s)]=h
    return f,runhashes
def check_07(src,prefixes):
    status=src.json('final_status.json')
    if status.get('revision')!='R3-grouped-v1':return None
    require(status.get('runs')==40 and status.get('unique_images')==14740 and status.get('writers')==82 and status.get('forms')==18 and status.get('seeds')==SEEDS and status.get('all_declared_artifacts_verified') and status.get('writer_partition_and_oof_alignment_verified'),'Wrong 07 final status')
    full={}
    for r in csvrows(src.read('input_audit.csv')):
        if r['status']!='selected':continue
        k=int(r['fold']),int(r['seed']);h=r['run_json_sha256']
        require(k not in full and k in prefixes and re.fullmatch(r'[a-f0-9]{64}',h) and h.startswith(prefixes[k]),'07 run hash disagrees with historical display')
        require(src.digest(f'fold{k[0]}_seed{k[1]}_run.json')==h,'07 run record hash mismatch')
        full[k]=h
    require(set(full)==set(prefixes),'07 original ledger incomplete')
    # Full row counts and uniqueness in original 07 outputs; detailed replay follows locally.
    for name,num in [('clean_oof_predictions.csv',14740*8),('stress_all.csv',40*156),('stress_behavior_all.csv',40*52),('gate_group_assignments.csv',None)]:
        rows=csvrows(src.read(name))
        require(len(rows)==num if num is not None else bool(rows),'Wrong 07 row count: '+name)
        if name=='clean_oof_predictions.csv':require(len({(r['seed'],r['filename']) for r in rows})==num,'Duplicate OOF rows')
    return full
def check_08(src,primary):
    v=src.json('primary_writer_bootstrap.json')
    require(v==primary,'08 primary JSON is not the original reported exact result')
    rows=csvrows(src.read('primary_bootstrap_draws.csv'));require(len(rows)==50000,'Missing bootstrap draws')
    vals=sorted(float(r['bootstrap_delta']) for r in rows)
    def quantile(q):
        k=(len(vals)-1)*q;i=int(k);return vals[i]+(vals[min(i+1,len(vals)-1)]-vals[i])*(k-i)
    require(all(abs(quantile(q)-v['writer_cluster_ci95'][i])<1e-12 for i,q in enumerate([.025,.975])),'Original bootstrap interval mismatch')
    return src.json('source_sha256.json')['files']
def collect(inputs,output,reference):
    logs,prefixes,config,primary=load_ref(reference)
    inputs=Path(inputs).resolve();output=Path(output).resolve()
    require(inputs.is_dir(),'Input folder not found')
    require(not output.is_relative_to(inputs),'Output must be outside inputs')
    require(not output.exists(),'Choose a new output folder (no overwrite)')
    output.mkdir(parents=True)
    folds={f:[] for f in FOLDS}; partial=[]; hashes={}; a7=[]; a8=[]; h7={}; sources=[]
    for src,marker in candidate_sources(inputs):
        if marker=='protocol_manifest.json':
            result=check_fold(src,logs,prefixes,config)
            if result is None:continue
            f,hs=result
            for k,h in hs.items():
                require(k not in hashes or hashes[k]==h,'Conflicting original run '+str(k))
                hashes[k]=h
            if len(hs)==8:folds[f].append(src)
            else:partial.append({'fold':f,'source':str(src),'found_seeds':sorted(k[1] for k in hs)})
        elif marker=='final_status.json':
            r=check_07(src,prefixes)
            if r is not None:
                require(not h7 or h7==r,'Conflicting 07 ledgers');h7=r;a7.append(src)
        elif marker=='primary_writer_bootstrap.json':check_08(src,primary);a8.append(src)
    selected={f:select_equal(v,f) for f,v in folds.items() if v}
    for k,v in hashes.items():
        if k in h7:require(v==h7[k],'Fold run differs from 07 original full hash')
    s7=select_equal(a7,'07') if a7 else None
    s8=select_equal(a8,'08') if a8 else None
    if s7 and s8:
        ref_hash=check_08(s8,primary)
        for n,h in ref_hash.items():require(s7.digest(safe(n))==h,'08 source input hash differs from original 07 '+n)
    def keep(src,name):
        dest=output/name;src.materialize_zip(dest)
        sources.append({'archive':name,'source':str(src),'original_zip_bytes_preserved':src.prefix is not None,'sha256':filehash(dest),'bytes':dest.stat().st_size})
    for f,src in selected.items():keep(src,f'AHAWP_R3_FOLD_{f}.zip')
    if s7:keep(s7,'AHAWP_R3_FINAL_aruer70f.zip')
    if s8:keep(s8,'AHAWP_R3_PRIMARY_6doush6w.zip')
    # Retrieve known historical archives if present; access is optional. Name/CRC
    # checks alone do not establish correspondence to original scientific results.
    hist=[]
    for name in ['G_HSPAIN_HMBD_STREAMLINED_EXTERNAL_8SEED.zip','G_HSPAIN_DHAD_RETROSPECTIVE_REPAIR_8SEED.zip','HSPAIN_DHAD_STATIC_REPLICATION_8SEED.zip']:
        paths=sorted(inputs.rglob(name))
        if not paths:continue
        hashes0={filehash(p) for p in paths};require(len(hashes0)==1,'Conflicting original historical ZIP '+name)
        with zipfile.ZipFile(paths[0]) as z:require(z.testzip() is None,'Corrupt historical ZIP '+name)
        import shutil;shutil.copyfile(paths[0],output/name)
        hist.append({'archive':name,'source':str(paths[0]),'sha256':next(iter(hashes0)),'bytes':(output/name).stat().st_size,'verification':'original filename and CRC; scientific provenance requires independent historical audit'})
    missing=[f for f in FOLDS if f not in selected]
    receipt={'status':'R3_ORIGINAL_ARCHIVES_COLLECTED_PENDING_STATISTICAL_REPLAY' if not missing and s7 and s8 else 'PARTIAL_ORIGINAL_OUTPUT_RECOVERY','original_fold_archives':len(selected),'missing_folds':missing,'partial_inputs_not_pooled':partial,'verified_run_json_prefixes':len(hashes),'original_07_available':bool(s7),'original_08_available':bool(s8),'full_07_08_source_hash_match':bool(s7 and s8),'original_archive_receipts':sources,'historical_archives_collected_not_scientifically_verified':hist,'new_model_training':False,'new_model_inference':False,'stable_public_release_verified':False}
    (output/'RECOVERY_RECEIPT.json').write_text(json.dumps(receipt,indent=2))
    archive=output.with_suffix('.zip');require(not archive.exists(),'Recovery ZIP already exists')
    with zipfile.ZipFile(archive,'w',zipfile.ZIP_STORED,allowZip64=True) as z:
        for f in sorted(output.iterdir()):
            if f.is_file():z.write(f,f.name)
    print(json.dumps(receipt,indent=2));print('Download:',archive)
    return receipt
if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--inputs',required=True,type=Path)
    ap.add_argument('--output',required=True,type=Path)
    ap.add_argument('--reference',type=Path,default=P/'writer_disjoint/exact_notebook_evidence')
    a=ap.parse_args();collect(a.inputs,a.output,a.reference)
