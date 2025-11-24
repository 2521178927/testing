def factorial_sequence(n=20):
    sequence = []
    fact = 1
    for i in range(1, n + 1):
        fact *= i
        sequence.append(fact)
    return sequence

print(factorial_sequence())