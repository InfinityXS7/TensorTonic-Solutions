import numpy as np
from math import floor, ceil
def percentiles(x: list, q: list) -> np.ndarray:
    x = sorted(x)
    ans = []
    for i in range(len(q)):
        r = (len(x) - 1) * q[i] / 100
        l = floor(r)
        u = ceil(r)
        val = (1 - (r - l)) * x[l] + (r - l) * x[u]
        ans.append(val)
    return np.array(ans)