import collections,difflib,json,re,sys
new_cls={};new_mem=collections.defaultdict(set);new_sup={}
for l in open('new_api.tsv'):
    p=l.rstrip('\n').split('\t')
    if p[0]=='C': new_cls[p[1]]=1; new_sup[p[1]]=[x for x in p[2].split(',') if x]
    else: new_mem[p[1]].add((p[0],p[2],p[3]))
old_cls=set();old_mem=collections.defaultdict(set)
for l in open('old_api.tsv'):
    p=l.rstrip('\n').split('\t')
    if p[0]=='C': old_cls.add(p[1])
    else: old_mem[p[1]].add((p[0],p[2],p[3]))
simple=collections.defaultdict(list)
for c in new_cls: simple[c.split('/')[-1]].append(c)
# 類別改名表
cmap={'net/minecraft/resources/ResourceLocation':'net/minecraft/resources/Identifier'}
for c in old_cls:
    if c not in new_cls and c not in cmap:
        cands=simple.get(c.split('/')[-1],[])
        if len(cands)==1: cmap[c]=cands[0]
def mapdesc(d):
    return re.sub(r'L([^;]+);',lambda m:'L'+cmap.get(m.group(1),m.group(1))+';',d)
def chain(c,seen=None):
    seen=seen if seen is not None else []
    if c in seen or c not in new_cls: return seen
    seen.append(c)
    for s in new_sup[c]: chain(s,seen)
    return seen
def find(owner,kind,name,desc):
    for c in chain(owner):
        if (kind,name,desc) in new_mem[c]: return c
    return None
def sim(a,b): return difflib.SequenceMatcher(None,a.lower(),b.lower()).ratio()
stats=collections.Counter();res=[];missing_classes=collections.Counter()
for l in open('map.tsv'):
    holder,mname,mdesc,target,status,rn,pn=l.rstrip('\n').split('\t')
    if target=='-':
        stats.update(['none']);res.append((holder,mname,mdesc,'none','[]',rn,pn));continue
    outs=[];worst='exact'
    for t in target.split('|'):
        k,owner,name,desc=t.split(':',3)
        kind='F' if k.startswith('F') else 'M'
        oldowner=owner
        owner=cmap.get(owner,owner);nd=mapdesc(desc)
        if owner not in new_cls:
            missing_classes[oldowner]+=1;outs.append((k,owner,name,desc,'noclass'));worst='noclass';continue
        f=find(owner,kind,name,nd)
        if f: outs.append((k,owner,name,nd,'exact'));continue
        # 改名推論
        cand=[]
        for c in chain(owner):
            for (kk,n2,d2) in new_mem[c]:
                if kk==kind and d2==nd and n2!=name and (kk,n2,d2) not in old_mem.get(c,set()) and not n2.startswith('lambda$') and not n2.startswith('access$'):
                    cand.append((c,n2))
        if len(cand)==1: outs.append((k,owner,cand[0][1],nd,'renamed'));worst='renamed' if worst=='exact' else worst
        elif len(cand)>1:
            cand.sort(key=lambda x:-sim(name,x[1]))
            outs.append((k,owner,cand[0][1],nd,'ambiguous:'+','.join(x[1] for x in cand[:4])));worst='ambiguous'
        else:
            outs.append((k,owner,name,nd,'missing'));worst='missing'
    stats.update([worst])
    res.append((holder,mname,mdesc,worst,json.dumps(outs),rn,pn))
print(stats);print(missing_classes.most_common(20))
with open('resolved.tsv','w') as o:
    for r in res: o.write('\t'.join(str(x) for x in r)+'\n')
