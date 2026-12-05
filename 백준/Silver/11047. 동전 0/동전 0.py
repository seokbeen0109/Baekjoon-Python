n, k=list(map(int, input().split()))


m=[int(input()) for _ in range (n)]

m.sort(reverse=True)
count=0
for money in m:
    if money>k:
        continue
    else:
        use=k//money
        count+=use
        k-=(money*use)

    if k==0:
        break

print(count)
        