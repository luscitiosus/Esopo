import xml.etree.ElementTree as ET,re,json,collections,unicodedata as U,difflib
exec(open('sel.py').read())
SEL="33 233 204 420 343 353 401 256 82 276 296 98 90 179 357 359 197 237 322 333 40 47 86 111 394 72 375 413 419 297".split()
def nf(s): return U.normalize('NFC',s)
FIX={'256':[],'401':[('δὸν','ᾖδον'),('Μύρμηκς','Μύρμηξ'),('Ο δὲ','Ὁ δὲ'),('εἶπον·“·','εἶπον·'),('·“·','“·')],
'322':[('ανθάνουσι','λανθάνουσι'),('ώήθη','ᾠήθη')],'296':[('ἔδῤῤιψεν','ἔῤῥιψεν'),('ἐφʼ οὐ','ἐφʼ οὗ'),('ἐωρακὼς','ἑωρακὼς')],
'413':[('ἐπέδῥιψψεν','ἐπέῤῥιψεν'),('καὶ οὖ ','καὶ οὗ '),('εὐθύς ἐγείρῃ','εὐθὺς ἐγείρῃ')],'375':[('ἑκ τῶν','ἐκ τῶν'),('ζητήσῃς','ζητήσῃς.“')],
'420':[('ἢριζον','ἤριζον'),('διἐλιπε','διέλιπε')],'333':[('τὸ γαρ','τὸ γὰρ')],'353':[('εὐρηκὼς','εὑρηκὼς')],'237':[('αἰ τῶν','αἱ τῶν')],'98':[('εὑρήσετε πάντα.·','εὑρήσετε πάντα.“'),(' el ',' et ')]}
for k,v in {'33':[('ἡδύνατο','ἠδύνατο')],'111':[('ἡδύνατο','ἠδύνατο'),('κιμελὴς','πιμελὴς')],'297':[('παρελάμιβανε','παρελάμβανε')],
 '233':[('ἂνδρα','ἄνδρα')],'90':[('ὀδὸν','ὁδὸν')],'72':[('ἢκουσε','ἤκουσε'),('παριων','παριὼν')],'40':[('ὑπ εὐτελῶν','ὑπʼ εὐτελῶν')],'394':[('ἑνα καθ','ἕνα καθ')]}.items(): FIX.setdefault(k,[]).extend(v)
FIX['401']+=[('οἴ μύρμηκες','οἱ μύρμηκες'),('Οί δὲ','Οἱ δὲ')]
WORD=re.compile(r"[\u0370-\u03ff\u1f00-\u1fff\u0300-\u036f]+[ʼ’']?")
g=ET.parse('glaux/xml/0096-002b.xml').getroot()
G=collections.defaultdict(list); freq=collections.Counter()
for s in g:
    for w in s:
        if (w.get('postag') or 'u')[0]=='u':continue
        l=nf(w.get('lemma') or ''); freq[l]+=1
        G[w.get('div_fabula')].append((nf(w.get('form') or ''),l,w.get('postag')))
keys=list(F)  # ordinal position in Halm
def strip(x): return ''.join(c for c in U.normalize('NFD',x.lower()) if not U.combining(c)).replace('ʼ','').replace('’','').replace("'",'')
idx={k:i+1 for i,k in enumerate(keys)}
out=[];miss=0
for n in SEL:
    h,ps=F[n]
    for a,b in FIX.get(n,[]):
        a,b=nf(a),nf(b); ps=[nf(p).replace(a,b) for p in ps]; h=nf(h).replace(a,b)
    ps=[nf(p) for p in ps]
    title=re.sub(r'\s*\(.*?\)\s*','',nf(h)).split('.',1)[1].strip(' .')
    toks=[m.group() for p in ps for m in WORD.finditer(p)]
    st=[strip(t) for t in toks]
    best=max(G,key=lambda k:len(set(st)&{strip(f) for f,_,_ in G[k]})/(len({strip(f) for f,_,_ in G[k]}|set(st))))
    gl=G[best]; sm=difflib.SequenceMatcher(a=st,b=[strip(f) for f,_,_ in gl],autojunk=False)
    an=[None]*len(toks)
    for i,j,k in sm.get_matching_blocks():
        for d in range(k): an[i+d]=gl[j+d][1:]
    for i,t in enumerate(toks):
        if an[i] is None:
            miss+=1
    out.append(dict(n=n,glaux=best,title=title,ps=ps,toks=[[t,*(an[i] or (None,None))] for i,t in enumerate(toks)]))
json.dump({'fables':out,'freq':freq.most_common()},open('aligned.json','w'),ensure_ascii=False)
print('miss',miss,sum(len(f['toks']) for f in out))
for f in out: print(f['n'],f['glaux'],f['title'],'|',' '.join(t[0] for t in f['toks'] if t[1] is None))
L={t[1] for f in out for t in f['toks'] if t[1]}
tot=sum(freq.values())
for N in (200,300): print(N,sum(c for _,c in freq.most_common(N))/tot)
top=[l for l,_ in freq.most_common(250)]
print(len(L),len(L|set(top)))
