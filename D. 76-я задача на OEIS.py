def is_prime_number(num):
    if num < 2:
        return False
    for divisor in range(2, int(num ** 0.5) + 1):
        if num % divisor == 0:
            return False
    return True
def get_first_primes(count):
    primes_list = []
    candidate = 2
    while len(primes_list) < count:
        if is_prime_number(candidate):
            primes_list.append(candidate)
        candidate += 1
    return primes_list
tests_count = int(input())
for _ in range(tests_count):
    n = int(input())
    primes = get_first_primes(n - 1)
    sequence = [1]
    sequence.append(primes[0])
    for i in range(1, n - 1):
        sequence.append(primes[i - 1] * primes[i])
    print(' '.join(map(str, sequence)))