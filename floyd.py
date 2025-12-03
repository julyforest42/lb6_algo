import math

INF = math.inf

# Матриця ваг
W = [
    [INF, 4,   1,   6,   INF, INF, INF, INF],
    [4,   INF, INF, 8,   INF, 3,   INF, INF],
    [1,   INF, INF, INF, INF, INF, INF, 2  ],
    [6,   8,   INF, INF, 3,   INF, INF, INF],
    [INF, INF, INF, 3,   INF, 9,   5,   INF],
    [INF, 3,   INF, INF, 9,   INF, 7,   1  ],
    [INF, INF, INF, INF, 5,   7,   INF, 7  ],
    [INF, INF, 2,   INF, INF, 1,   7,   INF]
]

def floyd_warshall(W):
    n = len(W)
    D = [row[:] for row in W]

    for k in range(n):
        for i in range(n):
            for j in range(n):
                if i==j:
                    D[i][j] = 0
                    continue
                if D[i][k] + D[k][j] < D[i][j]:
                    D[i][j] = D[i][k] + D[k][j]
    return D

D = floyd_warshall(W)

print("Матриця найкоротших шляхів:")
# Заголовок
header = "      " + "  ".join([f"{i+1:>3}" for i in range(len(D))])
print(header)
print("     " + "-" * (len(D) * 5))

# Рядки таблиці
for i, row in enumerate(D):
    line = f"{i+1:>3} | "
    for x in row:
        if x is INF:
            line += f"{'∞':>3}  "
        else:
            line += f"{int(x):>3}  "
    print(line)

