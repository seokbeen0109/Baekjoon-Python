import sys
input = sys.stdin.readline
from collections import deque

n,m,r=map(int, input().split())
graph = [[] for _ in range(n + 1)]
for _ in range(m):
    u, v = map(int, input().split())
    graph[u].append(v)
    graph[v].append(u)

for adj in graph:
    adj.sort(reverse=True)    

visited = [0] * (n + 1) 
cnt = 1
visited[r] = cnt
q = deque([r])

while q:
    cur=q.popleft()
    for nxt in graph[cur]:
        if visited[nxt]==0:
            cnt+=1
            visited[nxt]=cnt
            q.append(nxt)

print("\n".join(map(str, visited[1:])))