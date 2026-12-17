#РАНДОМАЙЗЕР КОМАНД И СОПЕРНИКОВ(С ГРУППОВЫМИ ЭТАПАМИ С ВЫБОРОМ КОЛИЧЕСТВА КОМАНД)
from random import *
a=int(input("введите количество участвующих бойцов"))
w=int(input("введите количество бойцов в каждой команде"))
b=int(input("введите количество команд в группе "))
v=[0]*(a+1)
k=[0]*w
q=[0]*(a+1)
g=0
u=0
f=0
o=0
p=0
n=0
m=0
y=0
j=0
o=0
c=0
t=2
for i in range (1,a+1):
    q[i-1]=v[i-1]
    v[i]=randint(1,a)
    while(v[i] in q):
        v[i]=randint(1,a)   
for i in range (a//w):
    u=u+1
    for i in range (0,w):
       k[i]=v[i+g+1]
    print(u , "команда:" ,*k)
    g=g+w
print(" ")
d=[0]*(u+1)
s=[0]*(u+1)
l=[0]*b
for i in range (1,u+1):
    d[i-1]=s[i-1]
    s[i]=randint(1,u)
    while(s[i] in d):
        s[i]=randint(1,u)
for i in range ((u//b)-1):
     o=o+1
     for i in range (0,b):
        l[i]=s[i+j+1]
     print(o, "группа:" ,*l)
     j=j+b 
c=len(s)-j-1
x=[0]*c
o=o+1
for i in range(0,c):
    x[i]=s[i+j+1]
print(o, "группа:" ,*x)   
print(" ") 
t=c//2
o=(o-1)*(b//2)+t
u=o
while (u!=1 ):
 if f==0 :
  d=[0]*(u+1)
  s=[0]*(u+1)
  l=[0]*2
  for i in range (1,u+1):
    d[i-1]=s[i-1]
    s[i]=randint(1,u)
    while(s[i] in d):
        s[i]=randint(1,u)
 else:
   d=[0]*(u+2)
   s=[0]*(u+2)
   l=[0]*2
   s[u+1]=f
   for i in range (1,u+1):
    d[i-1]=s[i-1]
    s[i]=randint(1,u)
    while(s[i] in d):
        s[i]=randint(1,u) 
   d[u]=s[u]
   while (s[u+1] in d):  
        s[u+1]=s[u+1]+1000  
   y=len(s)
   for i in range(1,y-1):
      s[0]=s[i]
      s[i]=s[i+1]
      s[i+1]=s[0]  
   u=u+1
 o=0
 f=0
 p=0
 j=0
 y=0
 p=s[u]
 r=[0]*u
 if u%2==0 :
   for i in range (u//2):
     o=o+1
     for i in range (0,2):
        l[i]=s[i+j+1]
     print(o, "соперники:" ,*l)
     j=j+2 
   print(" ") 
 else:
    for i in range (u//2):
     o=o+1
     for i in range (0,2):
        l[i]=s[i+j+1]
        r[i+j]=s[i+j+1]
     print(o, "соперники:" ,*l)
     j=j+2  
    f=randint(1,u)
    while(f in r):
       f=randint(1,u)
    if f==u :
       f=p
    print("команда" , f , "проходит без боя")
    print(" ")
 u=o
if f!=0 and f!=1 :
   print("1 соперники:" , "1", f)
if f!=0 and f==1 :
   print("1 соперники:" , "1", "1001")
#РАНДОМАЙЗЕР КОМАНД И СОПЕРНИКОВ(С ГРУППОВЫМИ ЭТАПАМИ С ВЫБОРОМ КОЛИЧЕСТВА КОМАНД)









