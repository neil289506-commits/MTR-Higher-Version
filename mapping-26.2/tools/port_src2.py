import sys,re,os,shutil,glob
sys.path.insert(0,'/home/claude/work')
from ymap import *
allmap=dict(ymap);allmap.update(manual)
allmap['net.minecraft.registry.Registry']='net.minecraft.core.Registry'
allmap['net.minecraft.world.GameRules']='net.minecraft.world.level.gamerules.GameRules'
for _y,_m in {
'net.minecraft.block.BlockState':'net.minecraft.world.level.block.state.BlockState',
'net.minecraft.client.item.TooltipContext':'net.minecraft.world.item.Item.TooltipContext',
'net.minecraft.client.render.Frustum':'net.minecraft.client.renderer.culling.Frustum',
'net.minecraft.client.render.RenderLayer':'net.minecraft.client.renderer.rendertype.RenderType',
'net.minecraft.client.render.block.entity.BlockEntityRenderer':'net.minecraft.client.renderer.blockentity.BlockEntityRenderer',
'net.minecraft.client.render.entity.EntityRenderer':'net.minecraft.client.renderer.entity.EntityRenderer',
'net.minecraft.item.Item':'net.minecraft.world.item.Item',
'net.minecraft.scoreboard.ScoreboardCriterion':'net.minecraft.world.scores.criteria.ObjectiveCriteria',
'net.minecraft.scoreboard.ScoreboardObjective':'net.minecraft.world.scores.Objective',
'net.minecraft.text.MutableText':'net.minecraft.network.chat.MutableComponent',
'net.minecraft.util.Hand':'net.minecraft.world.InteractionHand',
'net.minecraft.util.math.BlockPos':'net.minecraft.core.BlockPos',
'net.minecraft.world.BlockView':'net.minecraft.world.level.BlockGetter',
}.items(): allmap[_y]=_m
SRC=M+'fabric/1.20.4-mapping/src/main/java/'
DST='/home/claude/gen26/repo2/'
import os as _os
HOLDERS=set(f[:-5] for f in _os.listdir('/home/claude/gen26/fabric/26.2-mapping/src/main/java/org/mtr/mapping/holder'))
cnt=0;unmapped=set()
for f in glob.glob(SRC+'**/*.java',recursive=True):
    rel=os.path.relpath(f,SRC)
    s=open(f,encoding='utf-8').read()
    imps=re.findall(r'^import (net\.minecraft\.[\w.]+|com\.mojang\.[\w.]+);',s,re.M)
    ren={}
    for i in imps:
        if i.startswith('com.mojang.brigadier') or i.startswith('com.mojang.authlib'): continue
        n=allmap.get(i)
        if not n:
            unmapped.add(i);continue
        if n.split('.')[-1] in HOLDERS and n.split('.')[-1]!=i.split('.')[-1] or (n.split('.')[-1] in HOLDERS and not i.startswith('net.minecraft.')==False and False):
            ren[i.split('.')[-1]]=n
            s=s.replace('import '+i+';','')
        else:
            ren[i.split('.')[-1]]=n.split('.')[-1]
            s=s.replace('import '+i+';','import '+n+';')
    for a,b in ren.items():
        if a!=b: s=re.sub(r'(?<![\w.])'+a+r'(?![\w])',b,s)
    for y in sorted(allmap,key=len,reverse=True):
        s=re.sub(r'(?<![\w.])'+re.escape(y)+r'(?![\w])',allmap[y],s)
    os.makedirs(os.path.dirname(DST+rel),exist_ok=True)
    open(DST+rel,'w',encoding='utf-8').write(s);cnt+=1
print(cnt,'files');print('unmapped imports:',sorted(unmapped))
