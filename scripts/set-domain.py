"""Usage: python3 scripts/set-domain.py https://vasilis.cv
Swaps the site base URL (with and without scheme) in every text file, then rebuilds and verifies."""
import os,sys,subprocess
from urllib.parse import urlparse
here=os.path.dirname(os.path.abspath(__file__)); root=os.path.dirname(here)
if len(sys.argv)!=2: sys.exit(__doc__)
new=sys.argv[1].strip().rstrip('/')
u=urlparse(new)
if u.scheme not in('http','https') or not u.netloc or u.path: sys.exit('Give a base like https://example.com')
site=os.path.join(here,'site.txt')
old=open(site,encoding='utf-8').read().strip().rstrip('/')
oh=urlparse(old).netloc
EXT={'.html','.md','.txt','.xml','.json','.py','.css','.js','.svg'}
n=0
for d,dirs,files in os.walk(root):
    dirs[:]=[x for x in dirs if x!='.git']
    for f in files:
        if os.path.splitext(f)[1] not in EXT or f=='LICENSE': continue
        p=os.path.join(d,f)
        s=open(p,encoding='utf-8').read()
        r=s.replace(old,new).replace(oh,u.netloc)
        if r!=s: open(p,'w',encoding='utf-8').write(r); n+=1
open(site,'w',encoding='utf-8').write(new)
print('updated',n,'files; base is now',new)
for sc in('build.py','verify.py'):
    subprocess.run([sys.executable,os.path.join(here,sc)],check=True)
