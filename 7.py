def is_perfect(n):
    tong = 0
    for i in range(1, n):
        if n % i == 0:
            tong += i
    return tong == n
print("Cac so hoan hao < 1000 la:")
for x in range(1, 1000):
    if is_perfect(x):
        print(x, end=" ")
print()