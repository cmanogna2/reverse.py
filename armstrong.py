n = int(input().strip())

if n == 0:
    print(True)
else:
    digits = len(str(n))
    total = 0
    temp = n

    while temp > 0:
        digit = temp % 10
        total += digit ** digits
        temp //= 10

    if total == n:
        print(True)
    else:
        print(False)