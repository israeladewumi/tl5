import os
from bisect import *
f=os.listdir('/input')[0]
w=open('/output/'+f[:-2]+'out','w')
for line in open('/input/'+f).readlines()[2::2]:
    r = []
    for n in map(int, line.split()):
        r[(s:=bisect_left(r, n)):s+1]=[n]
    print(len(r), file=w)