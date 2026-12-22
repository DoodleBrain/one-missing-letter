# Build hanja/data/chars.json from Unihan (via mojidata) + Make Me a Hanzi dictionary.txt
import sqlite3,json,collections,sys
DB,MM,OUT=sys.argv[1],sys.argv[2],sys.argv[3]
c=sqlite3.connect(DB)
U=lambda s:chr(int(s.split('<')[0][2:],16))
edu=[r[0] for r in c.execute("select UCS from unihan_kKoreanEducationHanja")]
E=set(edu)
def q(sql,*a): return c.execute(sql,a).fetchall()
ks=set(r[0] for r in q("select distinct UCS from unihan_each_kHangul where value like '%:0%'"))  # KS X 1001 hanja
var=collections.defaultdict(set)
for t in ['unihan_each_kZVariant','unihan_each_kSemanticVariant','unihan_each_kTraditionalVariant']:
    for u,i,v in q(f'select * from "{t}"'):
        try: w=U(v)
        except: continue
        var[u].add(w);var[w].add(u)
for u,v in q('select * from unihan_kCompatibilityVariant'):
    var[u].add(U(v));var[U(v)].add(u)
mm={}
for line in open(MM):
    d=json.loads(line);mm[d['character']]=d
KMAP={'青':'靑','兹':'茲','⺼':'月','争':'爭','真':'眞','黄':'黃','吕':'呂','录':'彔','兑':'兌','尚':'尙','者':'者','卸':'卸','既':'旣','즉':'즉'}
def kform(ch):
    """Korean display form of a component; radical shapes (亻 氵 …) are kept as they are."""
    return KMAP.get(ch,ch)
def mmentry(ch):
    if ch in mm: return mm[ch],ch
    for v in sorted(var.get(ch,())):
        if v in mm: return mm[v],v
    return None,None
strokes={u:int(v.split()[0]) for u,v in q('select * from unihan_kTotalStrokes where UCS in (%s)'%','.join('?'*len(edu)),*edu)}
read={}
for u,i,v in q('select UCS,i,value from unihan_each_kHangul where UCS in (%s) order by UCS,i'%','.join('?'*len(edu)),*edu):
    h,src=v.split(':');read.setdefault(u,[]).append((h,'E' in src))
MANUAL={'務':'','倣':'⿰亻放','値':'⿰亻直','僞':'⿰亻爲','峯':'⿱山夆','愼':'⿰忄眞','慙':'⿱斬心','擧':'⿱與手','敎':'⿰孝攵','淸':'⿰氵靑','爲':'','眞':'','硏':'⿰石幵','窓':'⿱穴悤','竝':'⿰立立','絃':'⿰糹玄','緖':'⿰糹者','郞':'⿰良阝','鄕':'','鎭':'⿰金眞','鑛':'⿰金廣','隷':'⿰柰隶','顔':'⿰彦頁','飜':'⿰番飛','飮':'⿰飠欠','鬪':'','奬':'⿱將大','汚':'⿰氵亏','氷':'','査':'⿱木且','槪':'⿰木旣','旣':'⿰皀旡','卽':'⿰皀卩','敍':'⿰余攴','屛':'','粧':'⿰米庄','畓':'⿱水田','𮕩':''}
out=[]
for ch in edu:
    d,via=mmentry(ch)
    dec=d['decomposition'] if d else '？'
    if ch in MANUAL: dec=MANUAL[ch] or '？';d=None if dec=='？' else d
    ety=d.get('etymology') if d else None
    op=dec[0]
    parts=[kform(x) for x in dec[1:]] if op in '⿰⿱' and len(dec)==3 and '？' not in dec else []
    e=[h for h,ed in read[ch] if ed]
    out.append(dict(c=ch,r=e[0],r2=e[1:],s=strokes.get(ch),op=op if parts else '',p=parts,
        ph=kform(ety['phonetic']) if ety and ety.get('phonetic') else '',se=kform(ety['semantic']) if ety and ety.get('semantic') else '',
        t=(ety or {}).get('type',''),via=via if via and via!=ch else ''))
json.dump(out,open(OUT,'w'),ensure_ascii=False,indent=0)
two=[o for o in out if o['p']]
print('chars',len(out),'two-part',len(two),'via variant',sum(1 for o in out if o['via']))
print('multi E readings',sum(1 for o in out if o['r2']),[ (o['c'],o['r'],o['r2']) for o in out if o['r2']][:8])
comp=collections.Counter(x for o in two for x in o['p'])
print('distinct components',len(comp));print(''.join(k for k,_ in comp.most_common(60)))
nonks=[k for k in comp if k not in ks];print('components not in KS X 1001:',len(nonks),''.join(nonks))
for ch in '淸晴請情河休學紅讀國':
    o=next((o for o in out if o['c']==ch),None);print(ch,o and (o['op'],o['p'],o['ph'],o['se'],o['t'],o['via']))

# component info: strokes and a Unihan Korean reading (used when a component is not itself one of the 1,800)
comps=sorted({x for o in out for x in o['p']+[o['ph'],o['se']] if x})
cs={u:int(v.split()[0]) for u,v in q('select * from unihan_kTotalStrokes where UCS in (%s)'%','.join('?'*len(comps)),*comps)}
cr={}
for u,i,v in q('select UCS,i,value from unihan_each_kHangul where UCS in (%s) order by UCS,i'%','.join('?'*len(comps)),*comps):
    cr.setdefault(u,v.split(':')[0])
simp=set(u for (u,) in q('select distinct UCS from unihan_each_kTraditionalVariant'))
json.dump({k:{'s':cs.get(k),'r':cr.get(k,''),'z':int(k in simp and k not in ks and k not in E)} for k in comps},open(OUT.replace('chars.json','comps.json'),'w'),ensure_ascii=False)
print('components',len(comps),'no strokes',''.join(k for k in comps if k not in cs))
