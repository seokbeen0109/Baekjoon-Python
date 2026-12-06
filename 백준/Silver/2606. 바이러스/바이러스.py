import sys
input = sys.stdin.readline
from collections import deque
sys.setrecursionlimit(10**6)

n=int(input())
m=int(input())

graph=[[] for _ in range (n+1)]
for _ in range(m):
    u,v= map(int, input().split())
    graph[u].append(v)
    graph[v].append(u)

visited=[0]*(n+1)
cnt=0

def dfs(cur):
    global cnt
    cnt+=1
    visited[cur]=cnt
    for nxt in graph[cur]:
        if visited[nxt]==0:
            dfs(nxt)

dfs(1)

print(cnt-1)