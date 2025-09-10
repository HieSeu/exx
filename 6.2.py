def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

def first_n_primes():
    N = int(input("Nhap so luong N: "))
    count = 0
    num = 2
    print("Cac so nguyen to dau tien la:")
    while count < N:
        if is_prime(num):
            print(num, end=" ")
            count += 1
        num += 1
    print()

# test
first_n_primes()