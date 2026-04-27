def integer_sqrt(n):
    i = 0
    while (i + 1) * (i + 1) <= n:
        i += 1
    return i


print(integer_sqrt(16))
print(integer_sqrt(20))