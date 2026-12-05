
group=input().split('-')

result=sum(map(int, group[0].split('+')))

for g in group[1:]:
    result-=sum(map(int, g.split('+')))
print(result)