import os
p=os.environ['MAKEFUN_INPUT_DIR']+'/'
n,=os.listdir(p)
o=open(os.environ['MAKEFUN_OUTPUT_DIR']+'/'+n[:-2]+'out','w')
a=open(p+n)
next(a)
for l in a:
 r,c=map(int,l.split());c+=1;s=a.read(r*c)
 d=dict(enumerate(s));*f,e=map(s.find,'SE');k=0
 while f and e in d:f=[i+j for i in f for j in(1,-1,c,-c)if d.pop(i+j,'')>'#'];k+=1
 print(f and k or-1,file=o)
