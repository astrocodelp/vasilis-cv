import re,html
import os
root=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')+'/'
t=open(root+'SKILL.md',encoding='utf-8').read()
lines=t.splitlines(keepends=True)
def esc(s): return html.escape(s,quote=False)
def bold(s):
    out=[];pos=0
    for m in re.finditer(r'\*\*(.+?)\*\*',s):
        out.append(esc(s[pos:m.start()])); out.append('<span class="t-b">'+esc(m.group(0))+'</span>'); pos=m.end()
    out.append(esc(s[pos:])); return ''.join(out)
fm=0;res=[]
for i,l in enumerate(lines):
    body=l.rstrip('\n'); nl=l[len(body):]
    if body=='---':
        fm+=1; h='<span class="t-m">---</span>'
    elif fm==1:
        k,sep,v=body.partition(': ')
        h='<span class="t-k">'+esc(k)+'</span>'+esc(sep)+'<span class="t-v">'+esc(v)+'</span>'
    elif body.startswith('#'):
        h='<span class="t-h">'+esc(body)+'</span>'
    elif body.startswith('- '):
        h='<span class="t-m">-</span>'+bold(body[1:])
    else:
        h=bold(body)
    d=min(200+i*18,700)
    res.append('<span class="ln" style="--d:%dms">%s%s</span>'%(d,h,nl))
tpl=open(''+root+'scripts/index.template.html',encoding='utf-8').read()
open(root+'index.html','w',encoding='utf-8').write(tpl.replace('{{LINES}}',''.join(res)))
