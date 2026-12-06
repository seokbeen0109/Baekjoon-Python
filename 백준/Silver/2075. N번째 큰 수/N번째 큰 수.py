# n, m=list(map(int, input().split()))
import sys
input = sys.stdin.readline

import heapq

n=int(input())
heap=list(map(int, input().split()))
heapq.heapify(heap)

for _ in range(n-1):
    for x in map(int, input().split()):
        if x>heap[0]:
            heapq.heapreplace(heap, x)

print(heap[0])

