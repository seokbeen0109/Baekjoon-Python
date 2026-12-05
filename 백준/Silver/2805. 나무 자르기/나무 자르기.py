n, m=list(map(int, input().split()))

tree=list(map(int, input().split()))

start=1
end=max(tree)
answer=0

while start<=end:
    count=0
    mid=(start+end)//2

    for length in tree:
        if length>=mid:
            count+=length-mid

    if count>=m:
        answer=mid
        start=mid+1
    else:
        end=mid-1

print(answer)