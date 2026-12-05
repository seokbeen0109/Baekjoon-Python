n, m = map(int, input().split())
A = [list(map(int, input().split())) for _ in range(n)]

m, k = map(int, input().split())
B = [list(map(int, input().split())) for _ in range(m)]

C = [[0] * k for _ in range(n)]   # 결과는 N×K

for i in range(n):          # A의 행
    for j in range(k):      # B의 열
        for t in range(m):  # 같은 위치끼리 곱해서 더함
            C[i][j] += A[i][t] * B[t][j]

for row in C:
    print(' '.join(map(str, row)))