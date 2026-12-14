#!/usr/bin/env python3
"""Offline documentary verification. Not legal approval, native runtime tests, or publication."""
from pathlib import Path
import csv, json, hashlib, re, collections, sys
from urllib.parse import urldefrag, unquote
from jsonschema import validators
from referencing import Registry, Resource
from referencing.jsonschema import DRAFT202012
import yaml
if not __debug__: raise RuntimeError("Verification requires assertions enabled")
R=Path(__file__).resolve().parents[1]; T=R/'release/traceability'; M=R/'MANIFEST_SHA256.json'
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def rows(n):return list(csv.DictReader((T/n).open(encoding='utf-8',newline='')))
def inside(n):
 p=(R/n).resolve();assert p.is_relative_to(R) and p.is_file(),n;return p
files={p.relative_to(R).as_posix():p for p in R.rglob('*') if p.is_file() and not any(s in p.relative_to(R).parts for s in ('.git','__pycache__','.venv')) and p!=M}
assert len({n.casefold() for n in files})==len(files),'case collision'
assert not any(p.is_symlink() for p in files.values()),'symlink'
assert all(not any(x in n.split('/') for x in ('08_Prism_Library','Website','Restricted_Witnesses','Phase_Archives','Phase_Registers','private_review')) for n in files)
manifest=json.loads(M.read_text());assert manifest['files']=={n:{'sha256':h(p),'bytes':p.stat().st_size} for n,p in sorted(files.items())},'manifest drift'
for n,p in files.items():
 if p.suffix=='.json':json.loads(p.read_text(encoding='utf-8'))
 if p.suffix in ('.yml','.yaml','.cff'):yaml.safe_load(p.read_text(encoding='utf-8'))
 if p.suffix in ('.md','.csv','.txt','.json','.cff','.yml'):
  text=p.read_text(encoding='utf-8');assert not re.search(r'file_[a-f0-9]{24,}|https://chatgpt\.com/|/mnt/data/|Restricted_Witnesses/',text),('private locator',n)
native=rows('NATIVE_MEMBERS_737.csv');assert len(native)==737 and len({x['path'] for x in native})==737
for x in native:assert h(inside(x['path']))==x['sha256'] and x['runtime']=='NOT_RUN'
req=rows('NATIVE_REQUIREMENTS_289.csv');assert len(req)==289 and len({x['id'] for x in req})==289
assert collections.Counter(x['component'] for x in req)=={'Memory':35,'IFA':132,'YYSCC':122}
rc=0;rp=0
for x in req:
 assert x['statement'] and x['runtime']=='NOT_RUN';inside(x['compatibility']);a=x['source'].split(';') if x['source'] else [];b=x['sha256'].split(';') if x['sha256'] else []
 for n,d in zip(a,b,strict=True):assert h(inside(n))==d;rc+=1
 rp+=int(x['restricted_source_count'])
assert rp==3
anchors=rows('IFA_ANCHORS_372.csv');assert len(anchors)==372 and len({x['id'] for x in anchors})==372
ac=0;pr=0
for x in anchors:
 if x['target']:assert h(inside(x['target']))==x['sha256'];ac+=1
 else:assert x['visibility']=='PRIVATE_WITNESS_RETAINED_OUTSIDE_EDITION';pr+=1
assert (ac,pr)==(369,3)
decisions=rows('IFA_DECISIONS_40.csv');assert len(decisions)==40 and len({x['id'] for x in decisions})==40
for x in decisions:
 if x['target']:inside(x['target'])
 else:assert x['source_status']=='PRIVATE_WITNESS_RETAINED_OUTSIDE_EDITION' and x['id']=='D040'
for n,num in [('MEMORY_PROTOCOLS_35.csv',35),('MEMORY_DECISIONS_16.csv',16),('YYSCC_PHASES_13.csv',13),('MODERNIZATION_18.csv',18)]:
 a=rows(n);assert len(a)==num
 for x in a:
  if x.get('target'):inside(x['target'])
  for p in x.get('targets','').split(';'):
   if p:inside(p)
reg=Registry(); seen={}; sr=rows('SCHEMAS_192.csv');assert len(sr)==192
for x in sr:
 p=inside(x['path']);raw=p.read_bytes();assert h(p)==x['sha256'];o=json.loads(raw);validators.validator_for(o).check_schema(o);sid=o['$id'];assert sid==x['id'];assert sid not in seen or seen[sid]==raw;seen[sid]=raw;reg=reg.with_resource(sid,Resource.from_contents(o,default_specification=DRAFT202012));inside(x['canonical_target'])
assert len(seen)==191
def refs(o):
 if isinstance(o,dict):
  for k,v in o.items():
   if k in ('$ref','$dynamicRef') and isinstance(v,str):yield v
   else:yield from refs(v)
 elif isinstance(o,list):
  for v in o:yield from refs(v)
sr_count=0
for x in sr:
 o=json.loads(inside(x['path']).read_text());
 for v in refs(o):reg.resolver(o['$id']).lookup(v);sr_count+=1
assert sr_count==342
links=0
for n,p in sorted(files.items()):
 if p.suffix.lower()!='.md' and p.name!='llms.txt':continue
 text=re.sub(r'```.*?```','',p.read_text(encoding='utf-8'),flags=re.S)
 for href in re.findall(r'\]\(([^)]+)\)',text):
  v,_=urldefrag(href)
  if not v or re.match(r'^[A-Za-z][A-Za-z0-9+.-]*:',v):continue
  q=(p.parent/unquote(v)).resolve();assert q.is_relative_to(R) and q.exists(),(n,href);links+=1
for profile in ('Direct','Compact','Full'):
 d=R/'adoption/packages'/profile;assert h(d/'WORK_BRIEF.md')==h(R/f'adoption/templates/{profile.upper()}.md');assert h(d/'LICENSE.md')==h(R/'LICENSE.md')
 for n in ('README.md','WORK_BRIEF.md','EVIDENCE.md','AGENTS.md','SOURCE.md','LICENSE.md'):assert (d/n).is_file()
for n in ('README.md','QUICKSTART.md','AGENTS.md','llms.txt','ai.txt','LICENSE.md','CONTRIBUTING.md','SECURITY.md','CITATION.cff','CHANGELOG.md','GLOSSARY.md','RELEASE.json','.github/workflows/verify.yml'):inside(n)
assert h(R/'LICENSE.md')==h(R/'LICENSES/LicenseRef-YY-Source-Available-1.0.txt')
policy={}
for l in (R/'ai.txt').read_text().splitlines():
 if l and not l.startswith('#'):
  k,v=l.split(':',1);assert k not in policy;policy[k]=v.strip()
assert all(policy[k]=='allow' for k in ('Inference','Reading','Search','Retrieval','RAG','Retrieval-Only-Embeddings','Agent-Use'))
assert all(policy[k]=='disallow' for k in ('Training','Fine-Tuning','Alignment-Training','Distillation','Training-Dataset-Construction'))
assert policy['TDM-Reservation']=='1';tdm=json.loads((R/'tdm-policy.json').read_text());assert tdm['tdm_reservation']==1 and tdm['training']=='reserved' and tdm['activation'] in ('PENDING_EXACT_MEMBER_AUTHORIZATION','AUTHORIZED_EXACT_MEMBER_GRANT')
rel=json.loads((R/'RELEASE.json').read_text());assert rel['rights'] in ('PENDING_EXACT_MEMBER_CLEARANCE','EXACT_MEMBER_CLEARANCE_APPROVED') and rel['public_release'] in ('NOT_EXECUTED','AUTHORIZED_NOT_EXECUTED') and rel['native_runtime']=='NOT_RUN'
cff=yaml.safe_load((R/'CITATION.cff').read_text());assert cff['cff-version']=='1.2.0' and cff['title'] and cff['authors'] and cff['message']
print(json.dumps(dict(status='PASS',manifest_files=len(files),native_files=len(native),native_requirements=len(req),native_requirement_source_bindings=rc,restricted_requirement_source_bindings=rp,ifa_anchors=ac,private_ifa_anchors=pr,ifa_decisions=len(decisions),schemas=len(sr),unique_schema_ids=len(seen),schema_refs=sr_count,relative_markdown_path_links=links,adoption_packages=3,rights=rel['rights'],runtime='NOT_RUN',public_release=rel['public_release']),sort_keys=True))
