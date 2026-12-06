import json,os,re
W=lambda s:re.findall(r'\w+',s)
N=lambda s:[x for x in W(s)if x[0].isupper()]
V=os.getenv
I=V('MAKEFUN_INPUT_DIR','/input')
O=V('MAKEFUN_OUTPUT_DIR','/output')
n=os.listdir(I)[0]
c=json.load(open(I+'/'+n))
m=c['message']
g={x.lower()for x in W(m)if x[2:]}
q=c['mood']
M=dict(hp='yay',sd='hug',tr='nap',ax='safe',ag='vent',ec='hype',ln='alone',br='game')
r=[x for l in c['history']if l[0]=='u'for t in[l[6:]]if{y.lower()for y in W(t)if y[2:]}&g for x in N(t)]
json.dump({'reply':' '.join([c['name'],'x',M[q[0]+q[2]]]+r),'remember':N(m)[:10]},open(O+'/'+n[:-3]+'.out','w'))