import sys
input = sys.stdin.readline
from collections import deque
sys.setrecursionlimit(10**6)

n, k = map(int, input().split())

MAX=1000000
dist=[-1]*MAX
dist[n]=0
q=deque([n])

while q:
    x=q.popleft()
    if x==k:
        break
    for nx in (x-1, x+1, 2*x):
        if 0<=nx<MAX and dist[nx]==-1:
            dist[nx]=dist[x]+1
            q.append(nx)

print(dist[k])