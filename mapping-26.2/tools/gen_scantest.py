import re,collections
src=open('/home/claude/minecraft-transit-railway/minecraft-mappings/forge/1.20.4-generator/src/test/java/org/mtr/mapping/test/ClassScannerTest.java',encoding='utf-8').read()
new_cls=set(l.split('\t')[1] for l in open('new_api.tsv') if l.startswith('C\t'))
simple=collections.defaultdict(list)
for c in new_cls:
    simple[c.split('/')[-1].split('$')[-1]].append(c)
imports=re.findall(r'^import ([\w.*]+);',src,re.M)
explicit={i.split('.')[-1]:i for i in imports if not i.endswith('*')}
wild=[i[:-2] for i in imports if i.endswith('*')]
special={'ResourceLocation':'net/minecraft/resources/Identifier','RenderType':'net/minecraft/client/renderer/rendertype/RenderType','Matrix3f':'org/joml/Matrix3f','Matrix4f':'org/joml/Matrix4f','Vector3f':'org/joml/Vector3f'}
out=[];missing=[];moved=[]
for m in re.finditer(r'scanner\.(put|putAbstract|putInterface)\("(\w+)", ([\w.]+)\.class((?:, "[^"]*")*)\);',src):
    kind,name,ref,opts=m.groups()
    parts=ref.split('.')
    # 舊的完整內部名
    old=None
    if parts[0] in explicit:
        old=explicit[parts[0]].replace('.','/')+''.join('$'+p for p in parts[1:])
    else:
        for w in wild:
            c=w.replace('.','/')+'/'+parts[0]+''.join('$'+p for p in parts[1:])
            if c in new_cls: old=c;break
    new=None
    if parts[0] in special: new=special[parts[0]]+''.join('$'+p for p in parts[1:])
    elif old in new_cls: new=old
    elif parts[0] in special: new=special[parts[0]]+''.join('$'+p for p in parts[1:])
    else:
        cands=simple.get(parts[-1],[])
        if len(cands)==1: new=cands[0]; moved.append((ref,old,new))
    if not new: missing.append((name,ref,old)); continue
    out.append(f'\t\tscanner.{kind}("{name}", {new.replace("/",".").replace("$",".")}.class{opts});')
print('total',len(out),'moved',len(moved),'missing',len(missing))
for x in moved: print('MOVED',x)
for x in missing: print('MISSING',x)
open('scantest_body.txt','w').write('\n'.join(out))
