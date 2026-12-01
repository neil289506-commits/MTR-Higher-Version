import re,json,collections,sys
tab=json.load(open('/home/claude/work/yarn_methods.json'))
by_simple=collections.defaultdict(lambda:collections.defaultdict(set))
for k,v in tab.items():
    o,n=k.split('|')
    by_simple[o.split('/')[-1].split('$')[-1]][n].update(v)
# 父類別關係：用 new_api 的 super 資料（簡單名）
sup=collections.defaultdict(list)
cls={}
for l in open('/home/claude/work/new_api.tsv'):
    p=l.rstrip('\n').split('\t')
    if p[0]=='C':
        cls[p[1]]=p[2].split(',')
def chain(simple):
    out=[];todo=[c for c in cls if c.split('/')[-1].split('$')[-1]==simple]
    seen=set()
    while todo:
        c=todo.pop()
        if c in seen or c not in cls: continue
        seen.add(c);out.append(c.split('/')[-1].split('$')[-1])
        todo+= [x for x in cls[c] if x]
    return out
errs=open('/home/claude/gen26/merr.txt',encoding='utf-8').read().split('\n')
fixes=collections.defaultdict(list);skipped=collections.Counter()
i=0
while i<len(errs):
    m=re.match(r'(.*\.java):(\d+): error: cannot find symbol',errs[i])
    if m:
        blk=errs[i:i+6]
        sym=next((b for b in blk if 'symbol:' in b),'');loc=next((b for b in blk if 'location:' in b),'')
        ms=re.search(r'symbol:\s+method (\w+)\(',sym)
        lt=re.search(r'of type ([\w.<>?, ]+)$',loc) or re.search(r'location: (?:class|interface) ([\w.<>?, ]+)$',loc)
        if ms and lt:
            name=ms.group(1);owner=re.sub(r'<.*','',lt.group(1)).split('.')[-1]
            new=None
            for c in chain(owner):
                v=by_simple.get(c,{}).get(name)
                if v and len(v)==1: new=next(iter(v));break
            if new: fixes[m.group(1)].append((int(m.group(2)),name,new))
            else: skipped[(owner,name)]+=1
    i+=1
n=0
for f,lst in fixes.items():
    lines=open('/home/claude/gen26/'+f,encoding='utf-8').read().split('\n')
    for ln,old,new in lst:
        t=lines[ln-1]
        t2=re.sub(r'(?<![\w])'+old+r'\(',new+'(',t)
        if t2!=t: lines[ln-1]=t2;n+=1
    open('/home/claude/gen26/'+f,'w',encoding='utf-8').write('\n'.join(lines))
print('已套用',n,'處；無法自動處理',sum(skipped.values()))
print(skipped.most_common(25))
