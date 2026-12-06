import sys
input = sys.stdin.readline
from collections import deque
sys.setrecursionlimit(10**6)

n=int(input())

board=[list(map(int, input().strip())) for _ in range(n)]

dx=[-1, 1, 0, 0]
dy=[0, 0, -1, 1]

def dfs(x,y):
    board[x][y]=0
    count=1

    for d in range(4):
        nx, ny = x + dx[d], y+dy[d]
        if 0<=nx<n and 0<=ny<n and board[nx][ny]==1:
            count+=dfs(nx,ny)
    return count

result=[]
for i in range(n):
    for j in range(n):
        if board[i][j]==1:
            result.append(dfs(i,j))

result.sort()
print(len(result))
for r in result:
    print(r)

