import numpy as np

def expected_value_discrete(x: list, p: list) -> float:
    """
    Returns the expected value as a Python float.
    """
    # Write code here
    n=len(x)
    ans=0
    for i in range(n):
        ans+=x[i]*p[i]

    return ans