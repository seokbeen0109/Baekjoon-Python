import sys
input = sys.stdin.readline
sys.setrecursionlimit(10**6)

n,m,r=map(int, input().split())

graph=[[] for _ in range(n+1)]
for _ in range(m):
    u,v=map(int, input().split())
    graph[u].append(v)
    graph[v].append(u)

for adj in graph:
    adj.sort(reverse=True)

visited=[0]*(n+1)
cnt=0

def dfs(cur):
    global cnt
    cnt+=1
    visited[cur]=cnt
    for nxt in graph[cur]:
        if visited[nxt]==0:
            dfs(nxt)

dfs(r)

print("\n".join(map(str, visited[1:])))