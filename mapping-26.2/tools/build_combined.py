import json,re,collections
scan=json.load(open('/home/claude/gen26/build/existingMethods/fabric-26.2.json'))
# 索引 scan：class -> (name,desc) -> [records]
idx=collections.defaultdict(lambda:collections.defaultdict(list))
for cls,recs in scan.items():
    for r in recs:
        key=(r['name'],r['desc'])
        idx[cls][key].append(r)
combined={c:{'mappings':[], 'nullable':[]} for c in scan}
seen=set();stats=collections.Counter();unmatched=[]
def fmt_static(X): return re.sub(r'(?<!^)([A-Z])',r'_\1',X)
for l in open('resolved.tsv'):
    holder,mname,mdesc,st,outs,rn,pn=l.rstrip('\n').split('\t')
    if st in('none','noclass','missing'): stats[st]+=1;continue
    hc=holder.split('/')[-1]
    abstract=hc.endswith('AbstractMapping')
    cls=hc[:-len('AbstractMapping')] if abstract else hc
    if cls not in scan: stats['noscan']+=1;continue
    targets=json.loads(outs)
    if len(targets)!=1: stats['multi']+=1;continue   # 多目標先略過
    k,owner,name,desc,tst=targets[0]
    isfield=k.startswith('F')
    if isfield:
        m=re.match(r'(get|set)(\w+)Mapped$',mname)
        if not m or m.group(1)=='set': continue
        X=m.group(2)
        recs=[r for r in scan[cls] if r.get('field') and r['name']==name]
        if not recs: unmatched.append((cls,mname,name,'field'));stats['nofield']+=1;continue
        r=recs[0]
        mapped=fmt_static(X) if r['static'] else X
        entry={'signature':r['signature'],'names':[mapped,name]}
    else:
        mn=mname[:-1] if abstract and mname.endswith('2') else mname
        if mname=='<init>': recs=[r for r in scan[cls] if r['desc']==desc and r['name']==cls]
        else: recs=idx[cls].get((name,desc),[])
        if not recs: unmatched.append((cls,mname,name,desc));stats['nomethod']+=1;continue
        r=recs[0]
        entry={'signature':r['signature'],'names':[cls if mname=='<init>' else mn,name if mname!='<init>' else cls]}
        # 同時登記其他同名 desc 的紀錄（覆寫）
        for r2 in recs[1:]:
            e2={'signature':r2['signature'],'names':entry['names']}
            if (cls,e2['signature'],tuple(e2['names'])) not in seen:
                seen.add((cls,e2['signature'],tuple(e2['names'])));combined[cls]['mappings'].append(e2)
    kk=(cls,entry['signature'],tuple(entry['names']))
    if kk in seen: stats['dup']+=1;continue
    seen.add(kk);combined[cls]['mappings'].append(entry);stats['ok']+=1
    # nullable
    if rn=='1' or '1' in pn:
        combined[cls]['nullable'].append({'signature':entry['signature'],'names':entry['names'],'return':rn=='1','parameters':[c=='1' for c in pn]})
print(stats)
print(len(unmatched),unmatched[:10])
json.dump(combined,open('/home/claude/gen26/build/existingMethods/combined.json','w'))
