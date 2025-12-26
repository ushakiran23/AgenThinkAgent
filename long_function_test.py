def analyze_numbers(numbers):
    total = 0
    for n in numbers:
        total += n
        if n % 2 == 0:
            total += 1
        else:
            total -= 1
        total *= 2
        total = total // 3
        total += n
        total -= 5
        total += n * 2
        total -= 1
        total += n * 3
        total -= 2
    return total

print(analyze_numbers([1, 2, 3, 4, 5]))
