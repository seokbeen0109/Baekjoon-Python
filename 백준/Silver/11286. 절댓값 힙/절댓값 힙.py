# n, m=list(map(int, input().split()))
import sys
input = sys.stdin.readline

import heapq

n=int(input())
heap=[]
out=[]

for _ in range(n):
    a=int(input())
    if a!=0:
        heapq.heappush(heap,(abs(a),a))
    else:
        out.append(heapq.heappop(heap)[1] if heap else 0)

print("\n".join(map(str, out)))