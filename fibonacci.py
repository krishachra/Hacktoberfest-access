def fibonacci(n):
    """
    Returns a list of the first n Fibonacci numbers.
    """
    if n <= 0:
        return []
    sequence = [0, 1]
    while len(sequence) < n:
        sequence.append(sequence[-1] + sequence[-2])
    return sequence[:n]

# User input
count = int(input("How many Fibonacci numbers? "))
print(fibonacci(count))

# Test cases
assert fibonacci(5) == [0, 1, 1, 2, 3]
assert fibonacci(1) == [0]
