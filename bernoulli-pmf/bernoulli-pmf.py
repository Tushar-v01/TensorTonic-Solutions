import numpy as np

def bernoulli_pmf_and_moments(x: list, p: float) -> dict:
    """
    Returns a dictionary with pmf, mean, and variance.
    """
    # Write code here
    n=len(x)
    ans=np.empty(n)

    for i in range(n):
        if x[i]==0:
            ans[i]=1-p
        else:
            ans[i]=p
    sol={}
    sol["pmf"]=ans
    sol["mean"]=p
    sol["variance"]=p*(1-p)
    return sol