import sys
input = sys.stdin.readline
from collections import deque
sys.setrecursionlimit(10**6)

n,m,v=map(int, input().split())

graph=[[] for _ in range(n+1)]
for _ in range(m):
    a,b=map(int, input().split())
    graph[a].append(b)
    graph[b].append(a)

for adj in graph:
    adj.sort()

dvisited=[False]*(n+1)
bvisited=[False]*(n+1)

dfsa=[]
bfsa=[]

def dfs(cur):
    dvisited[cur]=True
    dfsa.append(cur)
    for nxt in graph[cur]:
        if dvisited[nxt]==False:
            dfs(nxt)

dfs(v)
print(*dfsa)

bvisited[v]=True
q=deque([v])

while q:
    cur=q.popleft()
    bfsa.append(cur)
    for nxt in graph[cur]:
        if bvisited[nxt]==False:
            bvisited[nxt]=True
            q.append(nxt)

print(*bfsa)