def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True
print("So 7 nguyen to?", is_prime(7))
print("So 10 nguyen to?", is_prime(10))