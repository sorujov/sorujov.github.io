import json,hashlib,sys,re
F=sys.argv[1]; N=json.load(open(F+'/narr.json')); S=json.load(open(F+'/starts.json')); k=0; o=['WEBVTT','']
f=lambda t:f'{int(t//3600):02d}:{int(t//60)%60:02d}:{t%60:06.3f}'
for t,s0 in zip(N,S):
    a=json.load(open(f"{F}/tts/{hashlib.md5(t.encode()).hexdigest()}.json")); p=0
    for m in re.finditer(r'[^.?!:]+[.?!:]+["”]?\s*|[^.?!:]+$',t):
        i,j=m.start(),m.end(); ws=t[i:j]; parts=[(i,j)]
        if len(ws)>95:
            c=[x.start()+1+i for x in re.finditer(r'[,;] ',ws)]; c=min(c,key=lambda x:abs(x-(i+j)/2)) if c else i+ws.rfind(' ',0,len(ws)//2); parts=[(i,c),(c,j)]
        for a0,b0 in parts:
            x=t[a0:b0].strip()
            if not x: continue
            u=a0+len(t[a0:b0])-len(t[a0:b0].lstrip()); v=u+len(x)-1; k+=1
            if len(x)>46: q=x.rfind(' ',0,len(x)//2+6); x=x[:q]+'\n'+x[q+1:]
            o+=[str(k),f"{f(s0+a['s'][u])} --> {f(s0+a['e'][v]+.1)}",x,'']
open(F+'/final.vtt','w').write('\n'.join(o))
