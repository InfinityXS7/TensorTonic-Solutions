import numpy as np

def mean_median_mode(x: list) -> dict:
    ans = dict()
    x = sorted(x)
    n = len(x)

    ans["mean"] = sum(x) / n

    if n % 2 != 0:
        ans["median"] = x[n // 2]
    else:
        ans["median"] = 0.5 * (x[n // 2] + x[n // 2 - 1])

    count = 1
    num = x[0]
    maxC = 1

    for i in range(1, n):
        if x[i] == x[i - 1]:
            count += 1
        else:
            count = 1

        if count > maxC:
            maxC = count
            num = x[i]

    ans["mode"] = num

    return ans