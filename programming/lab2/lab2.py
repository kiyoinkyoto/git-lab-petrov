# import random

# n = int(input("введите количество строк: "))
# m = int(input("введите количество столбцов: "))

# f = open("matrix.txt", "w")

# for i in range(n):
#     for j in range(m):
#         x = random.randint(-10, 20)
#         f.write(str(x) + " ")
#     f.write("\n")

# f.close()
# print("записана в файл matrix.txt")



try:
    f = open("matrix.txt", "r")
    a = []
    for line in f:
        s = line.split()
        if len(s) > 0:
            row = []
            for x in s:
                row.append(int(x))
            a.append(row)
    f.close()

    n = len(a)
    m = len(a[0])

    for j in range(m):
        for i in range(n - 1):
            for k in range(n - 1 - i):
                if a[k][j] < a[k + 1][j]:
                    a[k][j] , a[k + 1][j] = a[k + 1][j], a[k][j]

    f_out = open("result.txt", "w")
    print("полученная матрица:")
    for i in range(n):
        for j in range(m):
            print(a[i][j], end="\t")
            f_out.write(str(a[i][j]) + " ")
        print()
        f_out.write("\n")
    f_out.close()
except FileNotFoundError:
    print("ошибка: файл matrix.txt не найден")

