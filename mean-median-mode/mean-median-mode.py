from collections import Counter
import numpy as np

def mean_median_mode(x: list) -> dict:
    """
    Returns a dictionary with mean, median, and mode.
    """
    # Write code here
    n = len(x)
    ans = {}

    total = 0
    cnt = {}
    max_cnt = 0
    mode = None

    for i in range(n):
        total += x[i]
        cnt[x[i]] = cnt.get(x[i], 0) + 1
        if cnt[x[i]] > max_cnt:
            max_cnt = cnt[x[i]]
            mode = x[i]

    x=sorted(x)
    # return x
    if n % 2 == 0:  # n is even
        first = x[(n - 1) // 2]
        second = x[n // 2]
        median = (first + second) / 2
    else:
        median = x[n // 2]

    mean = total / n

    ans["mean"] = mean
    ans["median"] = median
    ans["mode"] = mode
    return ans
    