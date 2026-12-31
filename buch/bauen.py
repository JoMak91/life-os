# Baut buch.js aus den Kapiteln. Aufruf: python3 buch/bauen.py
import json,re,os
H=os.path.dirname(os.path.abspath(__file__));B=[];teil=''
for n in(1,2,3):
    for k in re.split(r'^# ',open(f'{H}/teil{n}.md',encoding='utf8').read(),flags=re.M)[1:]:
        kopf,*S=re.split(r'^## ',k,flags=re.M);z=kopf.strip().split('\n')
        neu=z[1][2:].strip() if len(z)>1 else ''
        P=[]
        for s in S:
            t,_,x=s.partition('\n');P.append([t.strip(),x.strip()])
        m=re.search(r'\n! (.*)$',P[-1][1]);assert m,(z[0]);P[-1][1]=P[-1][1][:m.start()].strip()
        assert len(P)==5,(z[0],len(P))
        B.append({'t':z[0].strip(),'teil':neu,'p':P,'u':m.group(1).strip()})
assert len(B)==30,len(B)
w=[len((a+' '+b).split()) for k in B for a,b in k['p']]
print(len(B),'Tage',len(w),'Seiten',sum(w),'Wörter, je Seite',min(w),'bis',max(w),'| je Tag',sum(w)//30)
open(f'{H}/../buch.js','w',encoding='utf8').write('window.BUCH='+json.dumps(B,ensure_ascii=False,separators=(',',':'))+';\n')
