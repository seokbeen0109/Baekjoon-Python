import sys
input = sys.stdin.readline
from collections import deque
sys.setrecursionlimit(10**6)

t=int(input())

for _ in range(t):
    n=int(input())
    board=[[-1]*n for _ in range(n)]
    kr, kc=map(int, input().split())
    gr, gc=map(int, input().split())

    board[kr][kc]=0

    q=deque([(kr, kc)])

    dr=[-2,-2,2,2,-1,-1,1,1]
    dc=[-1,1,-1,1,-2,2,-2,2]

    while q:
        r,c=q.popleft()
        if (r,c)==(gr,gc):
            break
        for d in range(8):
            nr, nc=r+dr[d], c+dc[d]
            if 0<=nr<n and 0<=nc<n and board[nr][nc]==-1:
                board[nr][nc]=board[r][c]+1
                q.append((nr,nc))

    print(board[gr][gc])