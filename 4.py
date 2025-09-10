def factorial(n):
    if n == 0 or n == 1:
        return 1
    kq = 1
    for i in range(2, n + 1):
        kq *= i
    return kq
print("Giai thua 5:", factorial(5))