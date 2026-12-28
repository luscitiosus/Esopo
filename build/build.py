#!/usr/bin/env python3
"""Genera docs/index.html. Uso: python3 build/build.py"""
import json,re,unicodedata as U,pathlib
B=pathlib.Path(__file__).parent
nf=lambda s:U.normalize('NFC',s)
A=json.loads((B/'aligned.json').read_text());L=json.loads((B/'lemmas.json').read_text())
ns={};exec((B/'fabulas.py').read_text(),ns);F=ns['F']
G={}
for l in (B/'glosas.txt').read_text().splitlines():
    p=l.split('|');G[L[int(p[0])]]=(p[1],p[2],p[3] if len(p)>3 else '')
G['οὐδέ']=('οὐδέ','y no, ni siquiera','');G['μηδέ']=('μηδέ','y no, ni siquiera (con μή)','')
ALIAS={'ὀράω':'ὁράω','ρ’ρ’ίπω':'ῥίπτω','παραλαμιβάνω':'παραλαμβάνω','ώηθη':'οἴομαι','γαρ':'γάρ','ἑκ':'ἐκ','ἑνοι':'εἷς'}
ALIAS={nf(k):nf(v) for k,v in ALIAS.items()}
G={nf(k):v for k,v in G.items()}
G['δέω2']=('δέω, fut. δήσω, aor. ἔδησα','atar','diadema');del G[nf('ἡδύνω')]
# correcciones manuales del análisis automático
OVR={'ἠδύνατο':('δύναμαι','v3siie---'),'πιμελὴς':('κιμελής','a-s---fn-'),'παρελάμβανε':('παραλαμβάνω','v3siia---'),
 'ἐδέθη':('δέω2','v3saip---'),'πρῶτον':('πρῶτος','d--------'),'ᾠήθη':('οἴομαι','v3saip---'),'γὰρ':('γάρ','g--------'),'οὗ':('ὅς',None)}
OVR={nf(k):v for k,v in OVR.items()}
FREQ={}
for l,c in A['freq']:
    l=ALIAS.get(l,l)
    if l!='E':FREQ[l]=FREQ.get(l,0)+c
total=sum(FREQ.values())
order=sorted(G,key=lambda l:(-FREQ.get(l,0),l))
ID={l:i for i,l in enumerate(order)}
words=[[re.split(r'[ ,(/]',G[l][0])[0],*G[l],FREQ.get(l,0)] for l in order]
# formas que el alineado no recogió
EXTRA={'μηδὲ':('μηδέ','d--------'),'οὐδὲ':('οὐδέ','d--------'),'οὐδʼ':('οὐδέ','d--------'),
 'ἔῤῥιψεν':('ῥίπτω','v3saia---'),'λανθάνουσι':('λανθάνω','v3ppia---')}
EXTRA={nf(k):v for k,v in EXTRA.items()}
WORD=re.compile(r"[\u0370-\u037d\u037f-\u0386\u0388-\u03ff\u1f00-\u1fff\u0300-\u036f]+[ʼ’]?")
fables=[]
for f in A['fables']:
    toks=iter(f['toks']);paras=[]
    for p in f['ps']:
        out=[];last=0
        for m in WORD.finditer(p):
            t,l,tag=next(toks); assert t==m.group(),(f['n'],t,m.group())
            if l is None and t not in OVR: l,tag=EXTRA[t]
            if t in OVR: l,tag=nf(OVR[t][0]),OVR[t][1] or 'p-s---mg-'
            l=ALIAS.get(l,l)
            out.append([p[last:m.start()],t,ID[l],tag]);last=m.end()
        paras.append([out,p[last:]])
    es,tr,note,qs=F[f['n']]
    fables.append(dict(n=f['n'],g=f['title'],es=es,p=paras,tr=tr,note=note,q=qs))
core={i for i,w in enumerate(words) if i<200}
def hard(f):
    t=[x[2] for p in f['p'] for x in p[0]]
    return len(set(t)-core)+len(t)/8
# lectura a fondo: los miembros deben reproducir el texto palabra por palabra
R={}
for block in (B/'lectura.txt').read_text().split('\n@'):
    lines=block.lstrip('@').split('\n');units=[];cola=[];com='';qs=[]
    for l in lines[1:]:
        if not l.strip(): continue
        if l[0]=='>': units.append([cola,l[2:]]);cola=[]
        elif l[0]=='*': com=l[2:]
        elif l[0]=='?': qs.append([x.strip() for x in l[2:].split('|')])
        else: g,e=l.split(' = ',1);cola.append([nf(g),e])
    assert not cola,lines[0]
    R[lines[0]]=dict(u=units,c=com,q=qs)
for f in fables:
    r=R[f['n']];toks=[x for p in f['p'] for x in p[0]];k=0
    for cola,_ in r['u']:
        for c in cola:
            parts=[];last=0
            for m in WORD.finditer(c[0]):
                assert k<len(toks) and toks[k][1]==m.group(),(f['n'],m.group(),toks[k][1] if k<len(toks) else None)
                parts.append([c[0][last:m.start()],k]);k+=1;last=m.end()
            c[0]=[parts,c[0][last:]]
    assert k==len(toks),(f['n'],'faltan palabras',k,len(toks))
    f['r']=r
fables.sort(key=hard)
data=json.dumps(dict(w=words,f=fables,total=total),ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
html=(B/'template.html').read_text().replace('/*FONT*/',(B/'porson.css').read_text()).replace('/*DATA*/null',data)
(B.parent/'docs'/'index.html').write_text(html)
(B.parent/'docs'/'.nojekyll').write_text('')
cov=lambda N:100*sum(w[4] for w in words[:N])/total
print(len(words),'lemas;',len(fables),'fábulas; cobertura 100/200/300:',*(round(cov(n)) for n in (100,200,300)))
