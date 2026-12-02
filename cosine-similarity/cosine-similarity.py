import numpy as np

def cosine_similarity(a: list, b: list) -> float:
    """
    Returns the cosine similarity as a Python float.
    """
    # Write code here
    dot = 0.0
    sum_sq_a = 0.0
    sum_sq_b = 0.0

    for i in range(len(a)):
        dot += a[i] * b[i]
        sum_sq_a += a[i] * a[i]
        sum_sq_b += b[i] * b[i]

    norm_a = sum_sq_a ** 0.5
    norm_b = sum_sq_b ** 0.5

    if norm_a == 0 or norm_b == 0:
        return 0.0

    return float(dot / (norm_a * norm_b))