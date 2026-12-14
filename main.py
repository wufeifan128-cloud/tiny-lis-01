import bisect,glob
a=map(int,open((p:=glob.glob('/input/*')[0])).read().split());o=open('/output'+p[6:-2]+'out','w')
for _ in[0]*next(a):
 d=[]
 for x in map(next,[a]*next(a)):d[(i:=bisect.bisect_left(d,x)):i+1]=[x]
 print(len(d),file=o)