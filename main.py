import os
f,=os.listdir('/input')
t,*I=open('/input/'+f).read().split()
o=''
while I:
 r,c,*I=I;r=int(r);w=int(c)+1
 s='#'*w+'#'.join(I[:r])+'#'*w;I=I[r:]
 e=s.find('E');a={s.find('S')};v=set();d=0
 while a and e not in a:v|=a;a={q for p in a for q in(p-1,p+1,p-w,p+w)if'#'<s[q]}-v;d+=1
 o+=f'{a and d or-1}\n'
open('/output/'+f[:-2]+'out','w').write(o)
