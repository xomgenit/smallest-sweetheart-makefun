import os,json,re
W=lambda s:re.findall(r'[^\W_]+',s)
N=lambda s:[w for w in W(s)if w[0].isupper()and w!='I']
M={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'woohoo','lonely':'together','bored':'game'}
d=os.environ.get('MAKEFUN_INPUT_DIR','/input');o=os.environ.get('MAKEFUN_OUTPUT_DIR','/output')
os.makedirs(o,exist_ok=True)
for f in os.listdir(d):
 if f[-3:]!='.in':continue
 a=json.load(open(d+'/'+f,encoding='utf-8'));m=a['message']
 s={w.lower()for w in W(m)if len(w)>2};r=[];L=None
 for h in a['history']:
  if h[:6]=='user: ':
   t=h[6:]
   if s&{w.lower()for w in W(t)if len(w)>2}:
    for n in N(t):
     if n not in r:r.append(n)
  elif h[:11]=='companion: ':L=h[11:]
 x=a['name']+', '+M[a['mood']]+'!'
 if r:x+=' '+', '.join(r)+'.'
 if L is not None and[w.lower()for w in W(x)]==[w.lower()for w in W(L)]:x+=' again'
 e=[];c=''
 for n in N(m):
  if len(c)+len(n)>99:e.append(c);c=n
  else:c=(c+' '+n).strip()
 if c:e.append(c)
 json.dump({'reply':x,'remember':e},open(o+'/'+f[:-3]+'.out','w',encoding='utf-8'),ensure_ascii=False)
