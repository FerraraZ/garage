"""merge.py APP KEY INCOMING: puts a delivered job into APP/data/KEY/ and links it from the main data files."""
import sys,re,os
A,K,I=sys.argv[1:4];D=f'{A}/data/{K}';os.makedirs(D,exist_ok=True);V=re.sub(r'-(.)',lambda m:m[1].upper(),K)
for f in ['parts','details','jobs','procedures','checks','safety']:
    s=f'{I}/{f}.js'
    if not os.path.exists(s):continue
    t=open(s).read()
    if not re.search(r'^\s*([\w\'"]+: |\.\.\.)',t,re.M):print('empty, skipped:',s);continue
    if 'export default' not in t:
        L=t.split('\n');n=next(i for i,l in enumerate(L) if re.match(r'  [\w]+: ',l))
        t='\n'.join(l for l in L[:n] if l.startswith(('const','let')))+'\nexport default {\n'+'\n'.join(L[n:]).rstrip()+'\n};\n'
    t='\n'.join(l for l in t.split('\n') if not re.match(r'//.*(Add |add inside|goes into|power window job, disconnect)',l)).lstrip('\n')
    open(f'{D}/{f}.js','w').write(t)
    m=f'{A}/data/{f}.js';x=open(m).read();imp=f"import {V} from './{K}/{f}.js';\n"
    if imp in x:continue
    x=imp+x
    n=x.index('const parts = {') if f=='parts' else x.index('export default {');e=x.index('\n};',n);x=x[:e]+f'\n  ...{V},'+x[e:]
    assert f'...{V},' in x,(f);open(m,'w').write(x)
