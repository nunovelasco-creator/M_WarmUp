#!/usr/bin/env python3
import hashlib,json,shutil,tarfile
from pathlib import Path
spec=json.loads(Path('apps/warmup/app.json').read_text())
v=spec['version']; assert spec['id']=='warmup' and spec['title']=='M_WarmUp'
assert spec['requires']=={'idrive7-renderd':'2.1.15'}
out=Path('release');out.mkdir(exist_ok=True)
pkg=out/f'warmup@{v}.tgz'; icon=out/'warmup.png'
shutil.copyfile(Path('.upstream/dist')/pkg.name,pkg)
shutil.copyfile('branding/icon.png',icon)
sha=lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
assert sha(icon)=='6edfed2f76e5e3c06e0c58341772ae31fa28a90c6e94795e520c5e146425236b'
with tarfile.open(pkg,'r:gz') as t:
    names=t.getnames()
    assert not any('oap-sdk' in n for n in names)
    assert 'package/LICENSE' in names
    manifest=json.load(t.extractfile('package/package.json'))
    assert manifest['name']=='warmup' and manifest['version']==v
    assert manifest['mguAppStartType']=='autostart'
    runtime=json.load(t.extractfile('package/javascript/kit/app-spec.json'))
    assert runtime['title']=='M_WarmUp'
    assert t.extractfile('package/rhmiData/variantGroups/Common/images/warmup_icon.png').read()==icon.read_bytes()
    widgets=[n for n in names if n.endswith('/warmup_widget_icon.png')]
    assert widgets and all(t.extractfile(n).read()==icon.read_bytes() for n in widgets)
    for p in Path('apps/warmup').glob('*.js'):
        name='app.js' if p.name=='main.js' else p.name
        data=t.extractfile('package/javascript/'+name).read()
        assert data==p.read_bytes() or (p.name=='main.js' and data.endswith(p.read_bytes()) and all(l.startswith(b'// ') for l in data[:-len(p.read_bytes())].splitlines())), p
url='https://github.com/nunovelasco-creator/M_WarmUp/releases/download/v'+v+'/'
e={'id':'warmup','kind':'app','title':'M_WarmUp','version':v,'description':spec['description']+' | M_STORE branding; physical MGU validation pending.',
   'author':'cauliflowermossgrape and contributors; M_WarmUp adaptation by nunovelasco-creator','requires':{'idrive7-renderd':'2.1.19'},'mguHmi':['ID7'],'uninstallable':True,
   'texts':spec.get('texts',{}),'artifact':{'name':pkg.name,'size':pkg.stat().st_size,'sha256':sha(pkg),'url':url+'warmup%40'+v+'.tgz'},'icon':url+icon.name,'iconSha256':sha(icon)}
(out/'catalog.json').write_text(json.dumps({'schema':2,'components':[e]},ensure_ascii=False,indent=2)+'\n')
