import os
h,=os.listdir('/input/')
t=open('/input/'+h)
y=open('/output/'+h[:-2]+'out','w')
next(t)
for w in t:
 p,s=map(int,w.split());s+=1
 r=t.read(p*s)
 e=dict(enumerate(r));*f,d=map(r.find,'SE');a=0
 while f and d in e:f=[n+i for n in f for i in(1,-1,s,-s) if e.pop(n+i,'')>'#'];a+=1
 print(f and a or-1, file=y)
