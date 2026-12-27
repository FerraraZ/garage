import re,json,sys
A='/tmp/next_d/data/'
def ed(f,fn):
    t=open(A+f).read();u=fn(t);print(f,'changed' if t!=u else 'SAME');open(A+f,'w').write(u)
N=r'-?\d*\.?\d+'
z=lambda s:f'{round(float(s)-.9,4):g}'
# fallback lower panel out
def low(t):
    a=t.index('  removeLowerPanel: {');b=t.index('  ...windows,');return t[:a]+t[b:]
ed('procedures.js',low)
V=re.compile(rf'(view: \{{ from: \[{N}, {N}, )({N})(\], at: \[1\.85, {N}, )({N})(\])');P=re.compile(rf'(pivot: \[1\.85, {N}, )({N})(\])')
def mir(t):
    t,n=V.subn(lambda m:m[1]+z(m[2])+m[3]+z(m[4])+m[5],t);t,k=P.subn(lambda m:m[1]+z(m[2])+m[3],t);print(n,k);return t
for f in('mirrors/checks.js','mirrors/procedures.js'):ed(f,mir)
ed('mirrors/parts.js',lambda t:t.replace('anchor: [1.71, -1.215, -7.56]','anchor: [1.71, -1.215, -8.46]'))
c='{ from: [1.6, 0.4, -13.4], at: [0, -2.7, -10.7] }';d='{ from: [1.6, 0.4, -14.3], at: [0, -2.7, -11.6] }'
ed('windows/checks.js',lambda t:t.replace(c,d));ed('windows/procedures.js',lambda t:t.replace(c,d).replace("'door_window_switch_connector'], pivot: [0, -2.7, -10.7]","'door_window_switch_connector'], pivot: [0, -2.7, -11.6]"))
ed('vents/jobs.js',lambda t:t.replace("files: ['vents']","files: ['vents', 'dash']"))
ed('speakers/jobs.js',lambda t:t.replace("files: ['speakers']","files: ['speakers', 'dash']"))
