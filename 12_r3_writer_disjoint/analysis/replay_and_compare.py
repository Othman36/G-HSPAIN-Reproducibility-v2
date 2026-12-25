"""Full no-training replay from the original 40 runs, followed by exact primary analysis."""
import argparse, hashlib, json, subprocess, sys, tempfile
from pathlib import Path
import numpy as np
P=Path(__file__).resolve().parents[1]
ap=argparse.ArgumentParser(description=__doc__)
ap.add_argument('--inputs',type=Path,required=True)
ap.add_argument('--output',type=Path,required=True)
a=ap.parse_args()
if not a.inputs.is_dir(): ap.error('Inputs directory not found')
a.output.mkdir(parents=True,exist_ok=True)
if a.output.resolve().is_relative_to(a.inputs.resolve()): ap.error('Output must be outside input directory')
base=Path(tempfile.mkdtemp(prefix='R3_verified_replay_',dir=a.output))
def invoke(script,inputs,out):
    out.mkdir()
    subprocess.run([sys.executable,str(P/'analysis'/script),'--inputs',str(inputs.resolve()),'--output',str(out.resolve())],check=True)
    dirs=[x for x in out.iterdir() if x.is_dir()]
    if len(dirs)!=1: raise RuntimeError('Expected one generated analysis directory')
    return dirs[0]
agg=invoke('07_aggregate_without_training.py',a.inputs,base/'07')
for f in ['ahawp_regular18_image_manifest.csv','ahawp_regular18_writer_partition_manifest.csv','ahawp_regular18_outer_writer_folds.csv','image_sha256.csv']:
    if (agg/f).read_bytes() != (P/'writer_disjoint/frozen_protocol'/f).read_bytes():
        raise RuntimeError('Recovered run manifests disagree with frozen package: '+f)
# Match the original Notebook 07 displayed run hash prefixes and the full-precision fold stdout.
# These independent provenance checks prevent substituted training runs.
import csv
refdir=P/'writer_disjoint/exact_notebook_evidence'
logs={(r['fold'],r['seed']):r for r in json.loads((refdir/'40_fold_seed_stdout_records.json').read_text())}
with (refdir/'40_original_run_json_sha256_prefixes.csv').open(newline='') as f:
    prefixes={(int(r['fold']),int(r['seed'])):r['sha256_prefix_displayed'] for r in csv.DictReader(f)}
if len(prefixes)!=40 or set(prefixes)!=set(logs): raise RuntimeError('Invalid original notebook reference')
for (fold,seed),prefix in prefixes.items():
    raw=(agg/f'fold{fold}_seed{seed}_run.json').read_bytes()
    if not hashlib.sha256(raw).hexdigest().startswith(prefix): raise RuntimeError(f'Original run hash prefix mismatch: {fold}/{seed}')
    rec=json.loads(raw)
    if rec['clean']!=logs[(fold,seed)]['clean_printed'] or rec['exact_planar_certification']!=logs[(fold,seed)]['numerical_certification_printed']:
        raise RuntimeError(f'Original stdout mismatch: {fold}/{seed}')

primary=invoke('08_primary_bootstrap_without_training.py',base/'07',base/'08')
ref=json.loads((P/'provenance/available_evidence_audit.json').read_text())['executed_primary_output_not_recomputed']
got=json.loads((primary/'primary_writer_bootstrap.json').read_text())
for k,v in ref.items():
    if isinstance(v,(float,list)):
        if not np.allclose(got[k],v,rtol=0,atol=1e-12):raise RuntimeError('Primary mismatch: '+k)
    elif got[k]!=v:raise RuntimeError('Primary mismatch: '+k)
(base/'replay_receipt.json').write_text(json.dumps({'status':'PASS_R3_RAW_REPLAY','fold_seed_artifacts':40,'primary_bootstrap_draws':50000,'frozen_manifests_match':True,'primary_matches_executed_notebook':True,'original_run_hash_prefixes_match':40,'original_stdout_matches':40,'no_model_training':True,'notebook07':str(agg),'notebook08':str(primary)},indent=2))
print('Full R3 replay matches frozen primary analysis:',base)
