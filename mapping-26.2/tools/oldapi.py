import re,sys,json
# 解析 proguard：輸出 old_api.tsv：C/M/F  mojang內部名 name desc
prim={'int':'I','long':'J','double':'D','float':'F','boolean':'Z','byte':'B','short':'S','char':'C','void':'V'}
def jvm(t):
    dims=0
    while t.endswith('[]'):
        dims+=1;t=t[:-2]
    d=prim.get(t) or 'L'+t.replace('.','/')+';'
    return '['*dims+d
cls=None
out=open('old_api.tsv','w')
for line in open('extra/mojmap-1.20.4.txt',encoding='utf-8'):
    if line.startswith('#') or not line.strip(): continue
    if not line.startswith(' '):
        m=re.match(r'(\S+) -> (\S+):',line)
        cls=m.group(1).replace('.','/'); out.write(f'C\t{cls}\n'); continue
    s=line.strip()
    m=re.match(r'(?:\d+:\d+:)?(\S+) (\w+|<init>)\(([^)]*)\)(?::\d+:\d+)? -> ',s)
    if m:
        ret,name,args=m.groups()
        d='('+''.join(jvm(x) for x in args.split(',') if x)+')'+jvm(ret)
        out.write(f'M\t{cls}\t{name}\t{d}\n'); continue
    m=re.match(r'(\S+) (\w+) -> ',s)
    if m:
        out.write(f'F\t{cls}\t{m.group(2)}\t{jvm(m.group(1))}\n')
