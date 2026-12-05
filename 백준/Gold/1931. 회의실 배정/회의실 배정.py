# n, k=list(map(int, input().split()))

n=int(input())

se=[list(map(int, input().split())) for _ in range(n)]

se.sort(key=lambda x: (x[1],x[0]))

count=0
last=0
for start, end in se:
    if start>=last:
        count+=1
        last=end
print(count)