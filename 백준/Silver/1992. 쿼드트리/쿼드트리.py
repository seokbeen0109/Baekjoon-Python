# n, k=list(map(int, input().split()))

n = int(input())
video = [input() for _ in range(n)]   # 공백이 없으니 문자열 그대로

result = []

def compress(x, y, size):
    color = video[x][y]

    for i in range(x, x + size):
        for j in range(y, y + size):
            if video[i][j] != color:
                half = size // 2
                result.append('(')
                compress(x,        y,        half)   # 왼쪽 위
                compress(x,        y + half, half)   # 오른쪽 위
                compress(x + half, y,        half)   # 왼쪽 아래
                compress(x + half, y + half, half)   # 오른쪽 아래
                result.append(')')
                return

    result.append(color)   # 전부 같은 색이면 그 숫자 하나

compress(0, 0, n)
print(''.join(result))