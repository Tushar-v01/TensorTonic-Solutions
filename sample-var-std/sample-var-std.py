import numpy as np

def sample_var_std(x: list) -> dict:
    """
    Returns a dictionary with variance and standard_deviation.
    """
    # Write code here
    n = len(x)
    mean = sum(x) / n          # from previous code

    total = 0
    for i in range(n):
        total += pow(x[i] - mean, 2)

    variance = total / (n - 1)
    sd = pow(variance, 0.5)    # square root

    return {"variance":variance,
            "standard_deviation":sd}