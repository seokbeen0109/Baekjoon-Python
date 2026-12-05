# n, k=list(map(int, input().split()))

n=int(input())

tile=[list(map(int, input().split())) for _ in range(n)]

count=[0, 0]

def cut(x,y,size):
    color=tile[x][y]

    for i in range(x, x+size):
        for j in range(y, y+size):
            if tile[i][j]!=color:
                half=size//2
                cut(x,y,half)
                cut(x,y+half, half)
                cut(x+half, y, half)
                cut(x+half, y+half, half)
                return

    count[color]+=1
cut(0,0,n)
print(count[0])
print(count[1])