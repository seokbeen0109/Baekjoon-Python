k, n=list(map(int, input().split()))

length=[int(input()) for _ in range(k)]

start=1
end=max(length)
answer=0

while start<=end:
    mid=(start+end)//2

    count=0

    for l in length:
        count+=l//mid

    if count>=n:
        answer=mid
        start=mid+1
    else:
        end=mid-1


print(answer)


