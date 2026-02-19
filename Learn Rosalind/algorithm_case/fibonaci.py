def fibobaci_loop(n):
    old, new = 1, 1
    for i in range(n - 1):
        old, new = new, old + new
    return old

print(fibobaci_loop(10))