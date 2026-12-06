import sys
import heapq

input = sys.stdin.readline

n=int(input())

heap=[]
out=[]
for _ in range(n):
    a=int(input())
    if a>0:
        heapq.heappush(heap,-a)
    else:
        out.append(-heapq.heappop(heap) if heap else 0)

print("\n".join(map(str, out)))