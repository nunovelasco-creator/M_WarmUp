#!/usr/bin/env python3
import hashlib,json,os,re,subprocess
from pathlib import Path
app=Path('apps/warmup')
state=Path('upstream-sync-state.json')
s=json.loads(state.read_text())
assert s['upstream']=='cauliflowermossgrape/idrive7-apps' and s['branch']=='main'
def git(*a):
    return subprocess.check_output(['git','-C','.upstream',*a])
def sem(v):
    assert re.fullmatch(r'\d+\.\d+\.\d+',v)
    return tuple(map(int,v.split('.')))
def spec(ref):
    return json.loads(git('show',ref+':apps/warmup/app.json'))
def brand(m,v):
    m=json.loads(json.dumps(m))
    m['title']='M_WarmUp'; m['version']=v
    if m.get('startWidget'): m['startWidget']['name']='M_WarmUp'
    for t in m.get('texts',{}).values(): t['title']='M_WarmUp'
    return m
def paths(ref):
    out={}
    for line in git('ls-tree','-r',ref,'--',str(app)).decode().splitlines():
        meta,p=line.split('\t',1)
        mode,typ,sha=meta.split()
        assert mode=='100644' and typ=='blob' and Path(p).parent==app, 'Unexpected source layout: '+p
        out[p]=sha
    return out
old=s['commit']
assert re.fullmatch(r'[0-9a-f]{40}',old)
git('merge-base','--is-ancestor',old,'origin/main')
head=old if os.getenv('GITHUB_EVENT_NAME')=='push' else git('rev-parse','origin/main').decode().strip()
before=paths(old); after=paths(head)
icon=Path('branding/icon.png').read_bytes()
assert hashlib.sha256(icon).hexdigest()=='e4c885491b538df15d6be9dfc75bcb459052e1b8fc2d0bb6e74c2084cec2f194'
assert (app/'icon.png').read_bytes()==icon
assert set(str(p) for p in app.iterdir())==set(before)
assert json.loads((app/'app.json').read_text())==brand(spec(old),s['version'])
for p in before:
    if p.endswith(('/app.json','/icon.png')): continue
    assert Path(p).read_bytes()==git('show',old+':'+p), 'Local code diverged: '+p
if before!=after:
    changes=git('diff','--name-only',old,head).decode().splitlines()
    assert not any(p.startswith(('kit/','third_party/','deploy/')) or p in ('package.json','mgu-repo.json','LICENSE') for p in changes), 'Shared infrastructure changed; review required'
    prev,new=spec(old),spec(head)
    for k in ('id','requires','mguHmi','autostart','signals','assets'):
        assert prev.get(k)==new.get(k), 'Compatibility contract changed: '+k
    a,b,c=max(sem(s['version']),sem(new['version']))
    v=f'{a}.{b}.{c+1}'
    for p in before.keys()-after.keys():
        assert not p.endswith(('/app.json','/icon.png'))
        Path(p).unlink()
    for p in after:
        if p.endswith(('/app.json','/icon.png')): continue
        assert p.endswith('.js'), 'New asset needs review: '+p
        Path(p).write_bytes(git('show',head+':'+p))
    (app/'app.json').write_text(json.dumps(brand(new,v),ensure_ascii=False,indent=2)+'\n')
    s.update(commit=head,version=v,upstreamVersion=new['version'])
    state.write_text(json.dumps(s,indent=2)+'\n')
else:
    head=old
    if subprocess.run(['gh','release','view','v'+s['version']],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL).returncode==0 and subprocess.run(['gh','release','view','catalog'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL).returncode==0:
        print('No relevant update; version already published.')
        raise SystemExit(0)
git('checkout','--detach',head)
for p in paths(head):
    if p.endswith(('/app.json','/icon.png')): continue
    assert Path(p).read_bytes()==git('show',head+':'+p)
subprocess.run(['git','add','-A','--',str(app),str(state)],check=True)
with open(os.environ['GITHUB_OUTPUT'],'a') as f:
    for k,v in {'ready':'true','version':s['version'],'source':head,'base':os.environ['GITHUB_SHA']}.items():
        print(f'{k}={v}',file=f)
