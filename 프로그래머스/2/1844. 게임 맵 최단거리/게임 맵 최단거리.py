from collections import deque
def solution(maps):
    answer = 0
    dist=[[-1]*len(maps[0]) for _ in range(len(maps))]
    dist[0][0]=1
    
    q=deque([(0,0)])
    dr=[-1,1,0,0]
    dc=[0,0,-1,1]
    
    while q:
        r,c=q.popleft()
        for d in range(4):
            nr,nc=r+dr[d], c+dc[d]
            if 0<=nr<len(maps) and 0<=nc<len(maps[0]) and maps[nr][nc]==1 and dist[nr][nc]==-1:
                dist[nr][nc]=dist[r][c]+1
                q.append((nr,nc))
    answer=dist[len(maps)-1][len(maps[0])-1]
    return answer