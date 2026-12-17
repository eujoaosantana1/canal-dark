import json,re,unicodedata,difflib
from roteiro import FR
n=lambda s:re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFD',s.lower()).encode('ascii','ignore').decode()) 
sub={'esta':'ta','estava':'tava','para':'pra','100':'cem','7':'sete','13':'treze','neusa':'neuza','corpo':'copo','tonhao':'tonhao'}
import sys
v=json.load(open('vz.json',encoding='utf-8'))
if any(n(x[0])=='corpo' for x in v):print('AVISO: a transcricao ouviu "corpo" (cabe num copo). Conferir de ouvido.')
R=[(i,w) for i,f in enumerate(FR) for w in f.split()]
A=[n(w) for _,w in R];B=[sub.get(n(x[0]),n(x[0])) for x in v];A2=['pra' if x=='para' else x for x in A]
T=[None]*len(A)
for t,i1,i2,j1,j2 in difflib.SequenceMatcher(None,A2,B,autojunk=False).get_opcodes():
    if t=='equal':
        for k in range(i2-i1):T[i1+k]=v[j1+k][1:]
    elif i2>i1:
        print(t,A[i1:i2],B[j1:j2]);a=v[j1][1] if j2>j1 else v[j1-1][2];b=v[j2-1][2] if j2>j1 else v[j1][1]
        for k in range(i2-i1):T[i1+k]=[a+(b-a)*k/(i2-i1),a+(b-a)*(k+1)/(i2-i1)]
o=[[] for _ in FR];last=0
for (i,w),(a,b) in zip(R,T):a=max(a,last);b=max(b,a+.04);last=a;o[i].append([w,round(a,3),round(b,3)])
json.dump(o,open('tempos.json','w'),ensure_ascii=False)
for i,f in enumerate(o):print(i,f[0][1],f[-1][2],' '.join(w[0] for w in f)[:50])
