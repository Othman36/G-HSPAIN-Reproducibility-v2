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
primary=invoke('08_primary_bootstrap_without_training.py',base/'07',base/'08')
ref=json.loads((P/'provenance/available_evidence_audit.json').read_text())['executed_primary_output_not_recomputed']
got=json.loads((primary/'primary_writer_bootstrap.json').read_text())
for k,v in ref.items():
    if isinstance(v,(float,list)):
        if not np.allclose(got[k],v,rtol=0,atol=1e-12):raise RuntimeError('Primary mismatch: '+k)
    elif got[k]!=v:raise RuntimeError('Primary mismatch: '+k)
(base/'replay_receipt.json').write_text(json.dumps({'status':'PASS_R3_RAW_REPLAY','fold_seed_artifacts':40,'primary_bootstrap_draws':50000,'frozen_manifests_match':True,'primary_matches_executed_notebook':True,'no_model_training':True,'notebook07':str(agg),'notebook08':str(primary)},indent=2))
print('Full R3 replay matches frozen primary analysis:',base)
