#!/usr/bin/env python3
"""Independent documentary edition checks; does not authenticate rights or native runtime."""
from pathlib import Path
import argparse, csv, json, hashlib, re, collections, sys
from urllib.parse import urlsplit, unquote
from markdown_it import MarkdownIt
from jsonschema import validators
import yaml
if not __debug__: raise RuntimeError('Verification requires assertions enabled')
R=Path(__file__).resolve().parents[1]

def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def data(p):return json.loads(p.read_text(encoding='utf-8'))
def digest_map(root,exclusions=()):
 return {p.relative_to(root).as_posix():{'sha256':sha(p),'bytes':p.stat().st_size} for p in sorted(root.rglob('*')) if p.is_file() and p.relative_to(root).as_posix() not in exclusions and not set(p.relative_to(root).parts)&{'.git','__pycache__','.venv'}}
def slug(text):return re.sub(r'[^\w\- ]','',text.lower(),flags=re.UNICODE).replace(' ','-')
def require(c,msg):
 if not c:raise ValueError(msg)

def check_links(root,paths):
 md=MarkdownIt('commonmark',{'html':True}); headings={}; parsed={}; local=[]; external=[]; errors=[]
 for n in paths:
  p=root/n
  if p.suffix.lower()!='.md' and p.name!='llms.txt':continue
  tokens=md.parse(p.read_text(encoding='utf-8')); parsed[n]=tokens; hs=set(); seen=collections.Counter()
  for i,t in enumerate(tokens):
   if t.type=='heading_open':
    x=slug(''.join(z.content for z in tokens[i+1].children or [] if z.type in ('text','code_inline'))); k=seen[x]; seen[x]+=1; hs.add(x+(f'-{k}' if k else ''))
   elif t.type=='html_block':hs.update(re.findall(r'\b(?:id|name)=["\']([^"\']+)["\']',t.content))
  headings[n]=hs
 for n,tokens in parsed.items():
  p=root/n
  for t in tokens:
   for z in t.children or []:
    if z.type not in ('link_open','image'):continue
    u=z.attrGet('href' if z.type=='link_open' else 'src'); v=urlsplit(u)
    if v.scheme or v.netloc:external.append((n,u));continue
    q=(p.parent/unquote(v.path)).resolve() if v.path else p
    target=q.relative_to(root).as_posix() if q.is_relative_to(root) else '!outside';local.append((n,u,target))
    if not q.is_relative_to(root) or not q.exists():errors.append((n,u,target,'MISSING_PATH'))
    elif v.fragment and q.suffix.lower()=='.md' and unquote(v.fragment) not in headings.get(target,set()):errors.append((n,u,target,'MISSING_ANCHOR'))
 return local,external,errors

def authorization_check(record,root,all_files,release):
 # This checks structure and exact bytes only. Identity/title and legal review must be authenticated outside this program.
 require(record.get('status')=='APPROVED','detached authorization not approved')
 require(record.get('release_version')==release.get('version'),'authorization version mismatch')
 require(release.get('status')=='AUTHORIZED_RELEASE_PAYLOAD','payload not finalized for publication')
 require(release.get('rights')=='EXACT_MEMBER_CLEARANCE_APPROVED','rights not cleared')
 require(release.get('license_activation')=='AUTHORIZED','license not authorized')
 require(record.get('manifest_sha256')==sha(root/'MANIFEST_SHA256.json'),'authorization manifest mismatch')
 require(record.get('license_sha256')==sha(root/'LICENSE.md'),'authorization license mismatch')
 require(record.get('audience')=='PUBLIC','authorization audience mismatch')
 require(record.get('native_scope')=='DOCUMENTARY_REFERENCE_ONLY','native scope not confirmed')
 for field in ('authorization_id','verified_rightsholder','authorization_evidence_ref','legal_review_ref','authorized_at','repository_identity','citation_attribution','security_reporting_channel'):
  value=record.get(field);require(isinstance(value,str) and value.strip() and not re.search(r'(?i)pending|unverified|placeholder|\[.*\]|not_verified',value),f'missing/placeholder {field}')
 require(record.get('identity_authentication')=='VERIFIED_BY_AUTHORIZED_PUBLISHER','publisher authentication missing')
 require(record.get('rights_scope_review')=='EXACT_MEMBER_REVIEWED','exact-member review missing')
 members=record.get('members');require(isinstance(members,list),'members not supplied'); keyed={x.get('path'):x for x in members};require(len(keyed)==len(members) and set(keyed)==set(all_files),'grant member coverage mismatch')
 for n,actual in all_files.items():
  row=keyed[n];require(row.get('sha256')==actual['sha256'],'grant member digest mismatch: '+n)
  require(row.get('decision')=='APPROVED_PUBLIC_DISTRIBUTION','grant not approved: '+n)
  for k in ('license','attribution','rights_basis_ref'):
   value=row.get(k);require(isinstance(value,str) and value.strip() and not re.search(r'(?i)pending|unverified|placeholder|\[.*\]',value),'missing '+k+': '+n)
  require(row.get('terms_compatibility')=='REVIEWED_COMPATIBLE','terms not reviewed: '+n)
 return 'STRUCTURAL_RECORD_PASS_AUTHENTICATION_MUST_BE_VERIFIED_EXTERNALLY'

def main():
 a=argparse.ArgumentParser();a.add_argument('--expected-manifest-sha256');a.add_argument('--cff-schema',type=Path);a.add_argument('--authorization',type=Path);a.add_argument('--require-public',action='store_true');args=a.parse_args()
 require(not args.require_public or args.authorization,'public qualification requires detached authorization')
 for p in R.rglob('*'):
  if set(p.relative_to(R).parts)&{'.git','__pycache__','.venv'}:continue
  require(not p.is_symlink(),'symlink: '+str(p.relative_to(R)))
 files=digest_map(R);actual={n:v for n,v in files.items() if n!='MANIFEST_SHA256.json'};manifest=data(R/'MANIFEST_SHA256.json');require(manifest['files']==actual,'manifest mismatch')
 if args.expected_manifest_sha256:require(sha(R/'MANIFEST_SHA256.json')==args.expected_manifest_sha256,'external manifest pin mismatch')
 for n in files:
  require(not any(x in n.split('/') for x in ('08_Prism_Library','Website','Restricted_Witnesses','Phase_Archives','Phase_Registers','private_review')),'excluded path '+n)
  p=R/n;require(p.suffix.lower() not in ('.zip','.tar','.gz','.7z','.rar','.pdf','.docx','.xlsx'),'unexpected archive or binary '+n)
  with p.open('rb') as stream:magic=stream.read(8)
  require(not magic.startswith((b'PK\x03\x04',b'\x1f\x8b',b'7z\xbc\xaf\x27\x1c')),'embedded archive magic '+n)
 # This deliberately excludes only the exact legacy anchor defects, bound to native bytes.
 local,external,errors=check_links(R,files)
 legacy=data(R/'release/traceability/LEGACY_NAVIGATION_EXCEPTIONS.json');src=legacy['source'];require(sha(R/src)==legacy['source_sha256'],'legacy witness drift');expected={(src,'#'+frag,src,'MISSING_ANCHOR') for frag in legacy['fragments']}
 require(set(errors)==expected,'unexpected link defect or stale exception: '+str(sorted(set(errors)^expected)))
 replacement=legacy['replacement'];require(replacement in files,'replacement navigation missing');require(all(x[0]!=replacement for x in errors),'replacement navigation broken')
 require(len([x for x in local if x[0]==replacement and re.search(r'/P\d{2}/(?:01_P00_MASTER|PHASE_MASTER|P12_FINAL_FREEZE_DECISION)\.md$',x[2])])>=13,'public phase navigation incomplete')
 rel=data(R/'RELEASE.json');version=rel.get('candidate_version',rel.get('version'));require(rel['base_architecture']=='1.0.0' and rel['components']=={'Framework Memory':'1.2.0','IFA':'1.1.0','YYSCC':'1.0.0'},'native version drift')
 for profile in ('Direct','Compact','Full'):
  d=R/'adoption/packages'/profile;pm=data(d/'PACKAGE_MANIFEST.json');require(pm['profile']==profile and pm['source_release']==version,'package identity drift');require(pm['files']==digest_map(d,('PACKAGE_MANIFEST.json',)),'package manifest drift')
  for name in ('LICENSE.md','ai.txt','tdm-policy.json'):require((d/name).read_bytes()==(R/name).read_bytes(),'package policy drift '+profile+'/'+name)
  require(sha(d/'WORK_BRIEF.md')==sha(R/f'adoption/templates/{profile.upper()}.md'),'package template drift');require(sha(d/'WORK_BRIEF.md') in (d/'SOURCE.md').read_text(),'source hash missing');require(not check_links(d,digest_map(d))[2],'standalone package link error')
 # Ensure declarations mirror one another; the legal text, not the declarations, controls actual grants.
 pairs={};allowed=('Inference','Reading','Search','Retrieval','RAG','Retrieval-Only-Embeddings','Agent-Use');reserved=('Training','Fine-Tuning','Alignment-Training','Distillation','Training-Dataset-Construction')
 for line in (R/'ai.txt').read_text().splitlines():
  if line and not line.startswith('#'):
   k,v=line.split(':',1);require(k not in pairs,'duplicate policy key');pairs[k]=v.strip()
 require(all(pairs[k]=='allow' for k in allowed) and all(pairs[k]=='disallow' for k in reserved),'AI policy drift');t=data(R/'tdm-policy.json');require(t['permitted_on_activation']==[x if x=='RAG' else x.lower() for x in allowed] and t['reserved']==[x.lower() for x in reserved],'AI policy declaration mismatch');require(t['tdm_reservation']==1 and pairs['TDM-Reservation']=='1','TDM reservation drift');require(t['scope']==pairs['Scope'] and t['statutory_exceptions']==pairs['Statutory-Exceptions'] and t['prior_valid_grants']==pairs['Prior-Valid-Grants'],'scope/exception drift')
 cff=yaml.safe_load((R/'CITATION.cff').read_text());require(cff.get('cff-version')=='1.2.0' and cff.get('title')=='Allzy Framework' and cff.get('version')==version,'CFF identity drift');require(cff.get('type') in ('software','dataset') and isinstance(cff.get('message'),str) and cff.get('authors') and all(isinstance(x,dict) and (x.get('name') or x.get('family-names')) for x in cff['authors']),'CFF required fields/author shape');require('license' not in cff or cff['license']!='LicenseRef-YY-Source-Available-1.0','custom license must not use SPDX-only CFF license field');cff_result='SCOPED_REQUIRED_FIELDS_AND_IDENTITY_PASS_FULL_SCHEMA_NOT_SUPPLIED'
 if args.cff_schema:
  schema=data(args.cff_schema);v=validators.validator_for(schema);v.check_schema(schema);v(schema).validate(cff);cff_result='FULL_SCHEMA_VALIDATION_PASS_SUPPLIED_SCHEMA'
 workflow=yaml.safe_load((R/'.github/workflows/verify.yml').read_text());require(set(workflow['on'])=={'push','pull_request','workflow_dispatch'},'workflow events');require(workflow['permissions']=={'contents':'read'},'workflow permissions');steps=workflow['jobs']['verify']['steps'];require(all(re.fullmatch(r'[^@]+@[a-f0-9]{40}',x['uses']) for x in steps if 'uses' in x),'floating action');require(steps[0]['with']['persist-credentials'] is False,'checkout retains token');require(not any('pull_request_target' in x for x in workflow['on']),'privileged trigger')
 if rel['status']=='LOCAL_FINAL_RELEASE':
  require(rel.get('publication_action')=='PROHIBITED_IN_YY09','local boundary drift')
  with (R/'LICENSE_SCOPE.csv').open(newline='',encoding='utf-8') as f:scope=list(csv.DictReader(f))
  keyed={x['path']:x for x in scope};require(len(keyed)==len(scope) and set(keyed)==set(files)-{'MANIFEST_SHA256.json','LICENSE_SCOPE.csv'},'license scope coverage mismatch')
  for n,row in keyed.items():
   require(row['sha256']==files[n]['sha256'],'license scope digest mismatch: '+n)
   require(row['proposed_terms']=='LicenseRef-YY-Source-Available-1.0_IF_RIGHTS_CLEARED' and row['grant_status']=='NOT_ACTIVATED','license scope grant drift: '+n)
 auth='NOT_REQUESTED';
 if args.authorization:auth=authorization_check(data(args.authorization),R,files,rel)
 if rel['status']=='PUBLIC_OWNER_GRANT':
  require(rel['rights']=='EXACT_MEMBER_CLEARANCE_APPROVED' and rel['license_activation']=='AUTHORIZED','owner grant status drift')
  require((R/'release/public-grant.md').is_file(),'grant record missing')
  with (R/'LICENSE_SCOPE.csv').open(newline='',encoding='utf-8') as f:scope=list(csv.DictReader(f))
  keyed={x['path']:x for x in scope};require(len(keyed)==len(scope) and set(keyed)==set(files)-{'MANIFEST_SHA256.json','LICENSE_SCOPE.csv'},'license scope coverage mismatch')
  for n,row in keyed.items():
   require(row['sha256']==files[n]['sha256'],'license scope digest mismatch: '+n)
   require(row['proposed_terms']=='LicenseRef-YY-Source-Available-1.0' and row['grant_status']=='APPROVED_PUBLIC_DISTRIBUTION','license scope grant drift: '+n)
 elif not args.authorization:
  require(rel['status'] in ('STATIC_QUALIFICATION_CANDIDATE','LOCAL_FINAL_RELEASE') and rel['rights']=='PENDING_EXACT_MEMBER_CLEARANCE' and rel['license_activation']=='NOT_ACTIVATED' and rel['public_release']=='NOT_EXECUTED','candidate status drift')
 print(json.dumps({'status':'PASS','scope':'STATIC_DOCUMENTARY_ONLY','files':len(files),'manifest_sha256':sha(R/'MANIFEST_SHA256.json'),'parsed_local_links':len(local),'resolved_local_links':len(local)-len(errors),'immutable_legacy_fragment_exceptions':len(errors),'unexpected_link_defects':len(set(errors)-expected),'unique_external_markdown_links':len({u for _,u in external}),'portable_packages':3,'cff':cff_result,'rights':rel['rights'],'native_runtime':rel['native_runtime'],'native_public_release':rel['native_public_release'],'authorization_record':auth,'github_remote_ci':'NOT_RUN'},sort_keys=True))
if __name__=='__main__':
 try: main()
 except (ValueError,AssertionError,KeyError) as e: print('FAIL:',e,file=sys.stderr);sys.exit(1)
