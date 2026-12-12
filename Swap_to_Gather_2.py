
def main():
    n=si()
    s=list(ss()) 
    i=0 
    d=defaultdict(int) 
    while i<n: 
        j=i
        while j<n and s[j]=='1':
            j+=1 
        if s[i]=='1':
            d[i]=j-i
        i=j+1 
    # print(d) 
    d=dict(sorted(d.items(),key=lambda x:x[1],reverse=True) )
    # print(d)
    m=max(d.values())
    if m==s.count('1'):
        print(0)
        return
    ind=[] 
    l=min(len(d.keys()),2)
    for k in d.keys():
        if l:
            ind.append(k) 
        l-=1
    # print(ind)
    op=s.count('1') 
    ans=math.inf
    for i in ind: 
        temp1,temp2=0,0
        req=op-d[i]
        # print(i,req,sep=' ')
        
        for j in range(i+d[i],n):
            if req==0:
                break 
            if s[j]=='0':                
                temp1+=1
            req-=1  
        if req>0: 
            for j in range(i-1,-1,-1):
                if req==0:
                    break 
                if s[j]=='0':
                    temp1+=1
                req-=1 
        req=op-d[i]
        # print(i,req,sep=' ')
        
        for j in range(i-1,-1,-1):
                if req==0:
                    break 
                if s[j]=='0':
                    temp2+=1
                req-=1
         
        if req>0: 
             for j in range(i+d[i],n):
                if req==0:
                    break 
                if s[j]=='0':                
                    temp2+=1
                req-=1 
        ans=min(ans,temp2,temp1)
        # print(i,ans,sep=' ')


    print(ans)
    


#Header_Files   
import os
import sys
from io import BytesIO, IOBase

import random
import os

from bisect import *
from typing import *
from collections import *
from copy import *
from functools import *
from heapq import *
from itertools import *
from string import *
import math
mod=1e9+7
def input(): return sys.stdin.readline().strip()


BUFsiZE=4096


#Fast IO using PyRival

RANDOM=random.randrange(1<<61,1<<62)


def Wrapper(x):
  return x ^ RANDOM

class FastIO(IOBase):
    newlines=0

    def __init__(self, file):
        self._fd=file.fileno()
        self.buffer=BytesIO()
        self.writable="x" in file.mode or "r" not in file.mode
        self.write=self.buffer.write if self.writable else None

    def read(self):
        while True:
            b=os.read(self._fd, max(
                os.fstat(self._fd).st_size, BUFsiZE))
            if not b:
                break
            ptr=self.buffer.tell()
            self.buffer.seek(0, 2), self.buffer.write(
                b), self.buffer.seek(ptr)
        self.newlines=0
        return self.buffer.read()

    def readline(self):
        while self.newlines == 0:
            b=os.read(self._fd, max(
                os.fstat(self._fd).st_size, BUFsiZE))
            self.newlines=b.count(b"\n") + (not b)
            ptr=self.buffer.tell()
            self.buffer.seek(0, 2), self.buffer.write(
                b), self.buffer.seek(ptr)
        self.newlines -= 1
        return self.buffer.readline()

    def flush(self):
        if self.writable:
            os.write(self._fd, self.buffer.getvalue())
            self.buffer.truncate(0), self.buffer.seek(0)


class IOWrapper(IOBase):
    def __init__(self, file):
        self.buffer=FastIO(file)
        self.flush=self.buffer.flush
        self.writable=self.buffer.writable
        self.write=lambda s: self.buffer.write(s.encode("ascii"))
        self.read=lambda: self.buffer.read().decode("ascii")
        self.readline=lambda: self.buffer.readline().decode("ascii")


sys.stdout=IOWrapper(sys.stdout)


def print(*args, end='\n', sep=''):
    for i in args:
        sys.stdout.write(str(i))
        sys.stdout.write(sep)
    sys.stdout.write(end)


def si(types=None):
    if not types:
        return int(input().strip())
    return int(types)


def sf(types=None):
    if not types:
        return float(input().strip())
    return float(types)


def ss(types=None):
    if not types:
        return list(input().strip())
    return list(str(types))


def li(types=None):
    if not types:
        return list(map(int, input().strip().split()))
    return list(map(int, str(types)))


def mi(types):
    return map(int, str(types))


def ms(types):
    return map(str, str(types))


def mf(types):
    return map(float, str(types))


def lf(types=None):
    if not types:
        return list(map(float, input().strip().split()))
    return list(map(float, str(types)))


def ls(types=None):
    if not types:
        return list(input().strip().split())
    return list(map(str, str(types)))

if __name__ == '__main__':
    main()