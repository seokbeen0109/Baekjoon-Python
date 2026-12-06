from collections import deque

def solution(begin, target, words):
    answer = 0
    if target not in words:
        return 0
    
    def diff(a,b):
        count=0
        for i in range(len(a)):
            if a[i]!=b[i]:
                count+=1
        return count==1
    
    dist={}
    dist[begin]=0
    q=deque([begin])
    
    while q:
        cur=q.popleft()
        if cur == target:
            break
        for w in words:
            if w not in dist and diff(cur, w):
                dist[w]=dist[cur]+1
                q.append(w)

    return dist.get(target,0)