import xml.etree.ElementTree as ET,re,sys
r=ET.parse('First1KGreek/data/tlg0096/tlg002/tlg0096.tlg002.1st1K-grc1.xml').getroot()
ns='{http://www.tei-c.org/ns/1.0}'
F={}
for d in r.iter(ns+'div'):
    if d.get('subtype')!='fabula':continue
    h=d.find(ns+'head')
    F[d.get('n')]=(' '.join(''.join(h.itertext()).split()), [' '.join(''.join(p.itertext()).split()) for p in d.findall(ns+'p')])
