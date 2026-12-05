# n, k=list(map(int, input().split()))

n=int(input())

time=list(map(int, input().split()))

time.sort()

sum=0
acc=0

for t in time:
    acc+=t
    sum+=acc
print(sum)