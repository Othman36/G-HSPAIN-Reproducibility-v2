"""Extract exact printed R3 fold records; never recreate raw predictions or run JSON.
Also verify the identical five-fold implementation and export deterministic image-level roles.
Run without train/inference: python analysis/extract_exact_notebook_evidence.py [--output DIR]
"""
import argparse, ast, hashlib, io, itertools, json, re, zipfile
from pathlib import Path
import numpy as np
import pandas as pd

P=Path(__file__).resolve().parents[1]
N=P/'writer_disjoint/executed'; F=P/'writer_disjoint/frozen_protocol'
T=P/'writer_disjoint/notebook_displayed_tables'
ap=argparse.ArgumentParser(description=__doc__)
ap.add_argument('--output',type=Path,default=P/'writer_disjoint/exact_notebook_evidence')
a=ap.parse_args(); O=a.output; O.mkdir(parents=True,exist_ok=True)
S=[42,123,2026,7,999,314,777,2024]; E=set(itertools.product(range(1,6),S))
def require(b,msg):
    if not b: raise RuntimeError(msg)
def sha(b): return hashlib.sha256(b).hexdigest()
def jwrite(name,obj): (O/name).write_text(json.dumps(obj,indent=2,allow_nan=False)+'\n',encoding='utf-8')
def read_nb(p): return json.loads(p.read_text(encoding='utf-8'))
def src(n,i): return ''.join(n['cells'][i]['source'])
def scalar_dict(val): return {k:v for k,v in val.items() if not isinstance(v,(dict,list))}
def extract_literal(block,marker):
    lines=re.findall('^'+re.escape(marker)+r' (\{.*\})$',block,re.M)
    require(len(lines)==1,'Missing or ambiguous printed record: '+marker)
    return ast.literal_eval(lines[0])

records=[]; synthetic=[]; source_hashes={}; common_cells=None; common_config=None; fold_seen=set()
for path in sorted(N.glob('*fold-*.ipynb')):
    n=read_nb(path); cfg=src(n,1)
    m=re.search(r'^FOLD = ([1-5])$',cfg,re.M); require(m is not None,'Fold not found')
    fold=int(m[1]); require(fold not in fold_seen,'Duplicate fold'); fold_seen.add(fold)
    norm=re.sub(r'^FOLD = [1-5]$', 'FOLD = <fold>',cfg,flags=re.M)
    code=[src(n,i) for i in range(2,10)]
    if common_cells is None: common_cells=code; common_config=norm
    require(code==common_cells and norm==common_config,'Unexpected code difference between folds')
    require(len(n['cells'])==10,'Unexpected notebook shape')
    out=''.join(''.join(x.get('text',[])) for x in n['cells'][9]['outputs'])
    matches=list(re.finditer(r'FOLD\s+(\d+)\s+SEED\s+(\d+)',out)); require(len(matches)==8, f'Fold {fold} not complete in stdout')
    require(f"'completed_seeds': {S}, 'missing_seeds': []" in out,'Missing completion report')
    source_hashes[str(fold)]={'notebook':path.name,'notebook_sha256':sha(path.read_bytes()),'stdout_sha256':sha(out.encode('utf-8'))}
    (O/f'fold{fold}_original_stdout.txt').write_text(out,encoding='utf-8')
    for i,m in enumerate(matches):
        f,s=map(int,m.groups());require(f==fold and s in S,'Wrong fold/seed')
        block=out[m.end():matches[i+1].start() if i+1<len(matches) else len(out)]
        clean=extract_literal(block,'CLEAN:'); cert=extract_literal(block,'EXACT PLANAR CERT:')
        require(cert['pass'] and cert['prediction_flip_rate']==0 and cert['gate_decision_flip_rate']==0,'Unexpected certification failure')
        require(clean['accepted']==clean['beneficial_corrections']+clean['harmful_interventions']+clean['neutral_accepted'],'Incorrect accepted count')
        require(clean['net_corrections']==clean['beneficial_corrections']-clean['harmful_interventions'],'Incorrect net count')
        require(abs(clean['delta_macro_f1']-(clean['g_hspain']['macro_f1']-clean['anchor']['macro_f1']))<1e-14,'F1 delta incorrect')
        records.append({'fold':f,'seed':s,'source_notebook_sha256':source_hashes[str(fold)]['notebook_sha256'],'clean_printed':clean,'numerical_certification_printed':cert})
        checks=cert['synthetic_dyadic_checks'];require({v['dtype'] for v in checks}=={'torch.float32','torch.float64'},'Missing original synthetic tests')
        for v in checks: synthetic.append({'fold':f,'seed':s,**v})
require(fold_seen==set(range(1,6)) and len(records)==40 and {(x['fold'],x['seed']) for x in records}==E,'Missing/duplicate fold-seed')
records.sort(key=lambda x:(x['fold'],x['seed']))
jwrite('40_fold_seed_stdout_records.json',records)
clean=pd.DataFrame([{'fold':x['fold'],'seed':x['seed'],**scalar_dict(x['clean_printed']),**{f'{v}_{k}':m for v in ('anchor','g_hspain','ungated') for k,m in x['clean_printed'][v].items()}} for x in records])
cert=pd.DataFrame([{'fold':x['fold'],'seed':x['seed'],**scalar_dict(x['numerical_certification_printed'])} for x in records])
synth=pd.DataFrame(synthetic).sort_values(['fold','seed','dtype'])
clean.to_csv(O/'40_clean_per_seed_full_printed_precision.csv',index=False)
cert.to_csv(O/'40_numerical_per_seed_full_printed_precision.csv',index=False)
synth.to_csv(O/'80_original_synthetic_dtype_checks.csv',index=False)
# Cross-check all shared columns against Notebook 07 display tables, which round floats.
for v,filename in [(clean,'40_clean_run_summaries'),(cert,'40_numerical_audits')]:
    ref=pd.read_csv(T/f'{filename}.csv').sort_values(['fold','seed']).reset_index(drop=True)
    v=v.sort_values(['fold','seed']).reset_index(drop=True)
    require(v[['fold','seed']].equals(ref[['fold','seed']]),'Seed coverage mismatch')
    for k in set(v.columns)&set(ref.columns):
        if pd.api.types.is_float_dtype(v[k]):
            require(np.allclose(v[k],ref[k],rtol=0,atol=5.1e-7),'Notebook 07 display mismatch '+k)
        else: require(v[k].equals(ref[k]),'Notebook 07 display mismatch '+k)
# Retain displayed original run hash prefixes (not full hashes).
n7=read_nb(N/'07_executed.ipynb')
table=pd.read_html(io.StringIO(''.join(n7['cells'][3]['outputs'][0]['data']['text/html'])),index_col=0)[0]
require(len(table)==40 and set(zip(table.fold,table.seed))==E and table.status.eq('selected').all(),'Notebook 07 audit coverage mismatch')
require(table.run_json_sha256.str.fullmatch(r'[0-9a-f]{46}\.\.\.').all(),'Unexpected hash display width')
prefixes=table[['fold','seed','run_json_sha256']].rename(columns={'run_json_sha256':'sha256_prefix_displayed'})
prefixes.sha256_prefix_displayed=prefixes.sha256_prefix_displayed.str[:-3]
require(prefixes.sha256_prefix_displayed.is_unique,'Ambiguous run hash prefixes')
prefixes.sort_values(['fold','seed']).to_csv(O/'40_original_run_json_sha256_prefixes.csv',index=False)
# Exact printed primary result, not the underlying bootstrap draws.
n8=read_nb(N/'08_executed.ipynb')
out=''.join(n8['cells'][2]['outputs'][0]['text']); primary=json.JSONDecoder().raw_decode(out[out.index('{'):])[0]
require(primary['bootstrap_draws']==50000 and primary['n_writers']==82 and primary['n_seeds']==8 and not primary['confirmatory_superiority_claim'],'Primary stdout mismatch')
jwrite('primary_50000_printed_exact.json',primary)
# Expand source-level writer manifest to exact image membership; no prediction reconstruction.
with zipfile.ZipFile(N/'AHAWP_R3_protocol.zip') as z:
    files=[x for x in z.namelist() if not x.endswith('/')]
    require(len(files)==len(set(files)) and z.testzip() is None,'Invalid protocol archive')
    for name in files: require((F/name).read_bytes()==z.read(name),'Frozen protocol bytes differ '+name)
    manifest_hashes={x:sha(z.read(x)) for x in sorted(files) if x.endswith('.csv')}
m=pd.read_csv(F/'ahawp_regular18_image_manifest.csv',dtype={'writer_id':str})
w=pd.read_csv(F/'ahawp_regular18_writer_partition_manifest.csv',dtype={'writer_id':str})
h=pd.read_csv(F/'image_sha256.csv',dtype={'writer_id':str})
m=m.merge(h,on=['filename','writer_id','class_label'],validate='one_to_one')
require(len(m)==14740 and m.filename.is_unique and m.writer_id.nunique()==82 and m.class_label.nunique()==18,'Invalid image manifest')
roles=m.merge(w,on='writer_id',validate='many_to_many').sort_values(['outer_fold','partition','writer_id','filename'])
require(len(roles)==73700 and not roles.duplicated(['outer_fold','filename']).any(),'Invalid expanded partition')
require(roles[roles.partition=='test'].filename.is_unique and len(roles[roles.partition=='test'])==14740,'Test set membership invalid')
roles[['outer_fold','partition','filename','writer_id','class_label','label','sha256','path']].to_csv(O/'all_fold_image_roles.csv',index=False)
# Inspect source code: same code across folds and explicit exact-arithmetic assumptions.
def check_fragments(s,fragments):
    for x in fragments: require(x in s,'Source assumption missing: '+x)
    return True
c=common_cells
assumptions={
 'valid_stencils_and_post_normalization_padding':check_fragments(c[2],['F.unfold(x,kernel_size=self.k,padding=0)','j=K-1-i','second=2.0*centre-nb[:,:,self.plus_idx]-nb[:,:,self.minus_idx]','feat=F.pad(feat,(self.r,self.r,self.r,self.r))','F.conv2d(x,self.kernel,padding=0)','return F.pad(y/safe,(1,1,1,1))']),
 'homogeneous_scale_and_zero_guards':check_fragments(c[2],['sigma_local=second.abs().mean(dim=2,keepdim=True)','sigma_global=second.abs().mean(dim=(2,3,4),keepdim=True)','sigma_eff=torch.maximum(sigma_local,self.alpha()*sigma_global)','safe=torch.where(sigma_eff>0,sigma_eff,torch.ones_like(sigma_eff))','safe=torch.where(scale>0,scale,torch.ones_like(scale))','q=torch.tanh(second/safe)','rel=(sigma_local/safe)']),
 'positive_fixed_residual_and_exact_fallback':check_fragments(c[2],['za=self.anchor(x); delta,d=self.proposal(x,True); zp=za+delta','score=torch.sigmoid(self.gate(feat)); mask=score>=self.tau','z=torch.where(mask[:,None],zp,za)']),
 'gate_depends_on_invariant_outputs':check_fragments(c[2],['torch.softmax(anchor_logits.float(),1)','torch.softmax(proposal_logits.float(),1)','torch_js(pa,pp)','rel=reliabilities.mean(dim=(2,3))','invariant_gate_features(za,zp,d["reliabilities"])']),
 'anchor_frozen_during_proposal':check_fragments(c[3],['anchor.eval()','p.requires_grad_(False)','AdamW(proposal.parameters()','with torch.no_grad(): za=anchor(x)']),
 'grouped_gate_calibration_and_optimizer':check_fragments(c[4],['assert not np.intersect1d(tr_idx%n_source,cal_idx%n_source).size','AdamW(gate.parameters()','gate.load_state_dict(best);gate.eval()']),
 'certification_and_deterministic_eval':check_fragments(c[6],['anchor_fp_before=state_fingerprint(anchor)','anchor_fp_after=state_fingerprint(anchor)','if anchor_fp_before != anchor_fp_after:','GuardedHSPAIN(anchor,proposal,gate,GATE_TAU).to(DEVICE).eval()','cert=numerical_audit(guarded,test_loader)']),
 'unclipped_transform_and_original_dyadic_check':check_fragments(c[5],['a=1.35,b=-0.10,strength=0.25,angle=0; no clipping','for dtype in (torch.float32,torch.float64):','transformed=sample*1.5+0.125+xx/256-yy/128'])}
# Parse literal hyperparameters, not execute notebook cells.
cfg=ast.parse(src(read_nb(next(N.glob('*fold-*.ipynb'))),1))
literal={}
for node in cfg.body:
    if isinstance(node,ast.Assign):
        try: v=ast.literal_eval(node.value)
        except (ValueError,SyntaxError): continue
        for t in node.targets:
            if isinstance(t,ast.Name):literal[t.id]=v
            elif isinstance(t,ast.Tuple) and isinstance(v,tuple) and len(t.elts)==len(v):
                literal.update({n.id:x for n,x in zip(t.elts,v) if isinstance(n,ast.Name)})
keys=re.search(r'config_frozen=\{k:globals\(\)\[k\] for k in (\[.*?\])\}',c[0])[1]
configuration={k:literal[k] for k in ast.literal_eval(keys)}
require(configuration['GATE_TAU']==.5 and configuration['ALPHA_MIN']>0 and configuration['PF_KERNELS']==(3,5,7),'Architecture constants changed')
expected_hash=sha(json.dumps({'revision':'R3-grouped-v1','manifests':manifest_hashes,'config':configuration},sort_keys=True).encode())
jwrite('source_configuration_reconstructed_from_frozen_inputs.json',{'scope':'Reconstructed from literal source constants and supplied frozen protocol ZIP; not a recovered runtime manifest.','revision':'R3-grouped-v1','seeds':S,'config':configuration,'manifest_hashes':manifest_hashes,'expected_config_hash_if_same_input_bytes':expected_hash})
maxima={k:float(cert[k].max()) for k in ['logit_max_dev','prob_max_dev','gate_score_max_dev']}
sm={str(dtype):{k:float(g[k].max()) for k in ['lap_max_abs_deviation','proposal_front_max_abs_deviation','reliability_max_abs_deviation']} for dtype,g in synth.groupby('dtype')}
jwrite('audit_receipt.json',{'scope':'Printed original notebook results and static source checks; no new inference/training, no recovered raw run JSON, predictions or bootstrap draws.','exact_stdout_run_records':40,'notebook07_display_crosschecked':True,'original_run_hash_prefixes':40,'prefix_hex_length':46,'image_role_rows':len(roles),'source_model_code_equal_across_folds':True,'assumptions':assumptions,'source_notebooks':source_hashes,'common_code_cell_sha256':{str(i+2):sha(v.encode()) for i,v in enumerate(c)},'original_discrete_audit_passes':int(cert['pass'].sum()),'original_test_numerical_maxima':maxima,'original_synthetic_dtype_checks':80,'synthetic_maxima':sm,'exact_primary_printed':primary})
print('PASS: 40 full-precision stdout records, 80 logged synthetic checks, 40 original 46-hex run-hash prefixes, 73,700 explicit image roles, 5 identical model sources. No training/inference.')
