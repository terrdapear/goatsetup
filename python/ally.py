from math import gcd, lcm, isqrt, log, e
from bisect import bisect_left, bisect_right, insort
from collections import defaultdict, Counter, deque
from itertools import permutations, combinations, islice
from heapq import heappush, heappop, heapify
from functools import cache, lru_cache

import sys
import os
from time import time

#sys.setrecursionlimit(250_000) # uncomment for recursion

if os.path.exists("hatdog.txt"):
    sys.stdin = open("hatdog.txt","r")

def main():
    out = []
    
    I = sys.stdin.readline
    O = out.append
    
    INF = 10**18
    MOD = 10**9 + 7 #998_244_353
    
    #._.-._.-._.-._.- start ._.-._.-._.-._.-#

    def solve():
        pass#ans

    #._.-._.-._.-._.-  end  ._.-._.-._.-._.-#

    t = 1
    t = int(I()) # comment if necessary
    for _ in range(t):
        solve()

    sys.stdout.write("\n".join(map(str,out))+"\n")

if __name__ == "__main__":
    start = time()
    main()
    end = time()
    if os.path.exists("hatdog.txt"):
        print(end-start)