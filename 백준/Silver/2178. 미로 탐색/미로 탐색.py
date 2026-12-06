import sys
input = sys.stdin.readline
from collections import deque
sys.setrecursionlimit(10**6)

n,m=map(int, input().split())

board=[list(map(int, input().strip())) for _ in range(n)]

dr=[-1,1,0,0]
dc=[0,0,-1,1]

visited=[[0]* m for _ in range(n)]
visited[0][0]=1
q=deque([(0,0)])

while q:
    r,c=q.popleft()
    for d in range(4):
        nr,nc=r+dr[d], c+dc[d]
        if 0<=nr<n and 0<=nc<m and board[nr][nc]==1 and visited[nr][nc]==0:
            visited[nr][nc]=visited[r][c]+1
            q.append((nr,nc))

print(visited[n-1][m-1])

