def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

def primes_less_than():
    n = int(input("Nhap mot so: "))
    print("Cac so nguyen to nho hon", n, ":")
    for i in range(2, n):
        if is_prime(i):
            print(i, end=" ")
    print()
primes_less_than()