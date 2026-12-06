import sys
input = sys.stdin.readline
from collections import deque
sys.setrecursionlimit(10**6)

t=int(input())

for _ in range(t):
    m, n, k = map(int, input().split())
    board = [[0] * m for _ in range(n)]

    for _ in range(k):
        x,y=map(int, input().split())
        board[y][x]=1

    dx=[-1,1,0,0]
    dy=[0,0,-1,1]

    def dfs(x,y):
        board[y][x]=0
        count=1

        for d in range(4):
            nx, ny= x+dx[d], y+dy[d]
            if 0<=nx<m and 0<=ny<n and board[ny][nx]==1:
                count+=dfs(nx,ny)
        return count

    worm=0

    for i in range(n):
        for j in range(m):
            if board[i][j]==1:
                dfs(j,i)
                worm+=1

    print(worm)


