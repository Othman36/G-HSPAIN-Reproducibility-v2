"""Safety tests with tiny NON-SCIENTIFIC fixtures, not dataset or run results."""
import tempfile, zipfile, sys
from pathlib import Path
from collect_saved_outputs import Source, select_equal, safe, collect, load_ref, check_fold, SEEDS, sha
import json
P=Path(__file__).resolve().parents[1]
def reject(fn):
    try: fn()
    except RuntimeError: return
    raise AssertionError('Unsafe/conflicting input accepted')
with tempfile.TemporaryDirectory() as tmp:
    root=Path(tmp)
    d=root/'toy'; d.mkdir(); (d/'toy.txt').write_bytes(b'test only')
    z=root/'toy.zip'
    with zipfile.ZipFile(z,'w') as out:out.writestr('toy.txt',b'test only')
    chosen=select_equal([Source(d),Source(z,'')],'test fixture')
    assert chosen.prefix==''
    (d/'toy.txt').write_bytes(b'different toy bytes')
    reject(lambda:select_equal([Source(d),Source(z,'')],'conflict fixture'))
    reject(lambda:safe('../outside'))
    reject(lambda:safe('C:/outside'))
    empty=root/'empty';empty.mkdir()
    r=collect(empty,root/'empty_recovery',P/'writer_disjoint/exact_notebook_evidence')
    assert r['status']=='PARTIAL_ORIGINAL_OUTPUT_RECOVERY' and r['missing_folds']==[1,2,3,4,5]
    # A syntactically valid but deliberately altered fake run cannot match original run identity.
    logs,prefixes,cfg,_=load_ref(P/'writer_disjoint/exact_notebook_evidence')
    fold=root/'fake';fold.mkdir();(fold/'partitions').mkdir();(fold/'runs').mkdir()
    for name in cfg['manifest_hashes']:
        (fold/'partitions'/name).write_bytes((P/'writer_disjoint/frozen_protocol'/name).read_bytes())
    payload={'revision':'R3-grouped-v1','manifests':cfg['manifest_hashes'],'config':cfg['config']}
    pr={'revision':payload['revision'],'manifest_hashes':cfg['manifest_hashes'],'config':cfg['config'],'config_hash':sha(json.dumps(payload,sort_keys=True).encode()),'fold':1,'seeds':SEEDS}
    (fold/'protocol_manifest.json').write_text(json.dumps(pr))
    (fold/'runs/fold1_seed42.json').write_text(json.dumps({'TEST_ONLY':True}))
    reject(lambda:check_fold(Source(fold),logs,prefixes,cfg))
print('PASS: identical direct/ZIP dedup, conflicting bytes rejected, unsafe paths rejected, missing inputs marked partial, nonoriginal run hash rejected.')
