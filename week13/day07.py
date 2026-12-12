def sieve(n):
    marks = [True] * (n + 1)
    marks[0] = marks[1] = False
    for i in range(2, int(n ** 0.5) + 1):
        if marks[i]:
            marks[i*i : n+1 : i] = [False] * len(marks[i*i : n+1 : i])
    primes = [idx for idx, is_prime in enumerate(marks) if is_prime]
    return primes


# 测试
p100 = sieve(100)
print("100以内素数列表:", p100)
print("100以内素数个数:", len(p100))

p1000 = sieve(1000)
print("1000以内素数个数:", len(p1000))
