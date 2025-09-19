def odd_numbers(n):
    numbers = []
    i = 0
    while i < n:
        i += 1
        if i % 2 != 0:
            numbers.append(i)

    print(numbers)

odd_numbers(8)