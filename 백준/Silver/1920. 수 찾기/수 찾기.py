# n, k=list(map(int, input().split()))

n=list(map(int, input().split()))
num=set(map(int, input().split()))

m=list(map(int, input().split()))
have=list(map(int, input().split()))

result=[]
for card in have:
    if card in num:
        result.append(1)
    else:
        result.append(0)

print("\n".join(map(str, result)))