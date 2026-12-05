import math

def nCr(n: int, k:int)->int:

    ans=1
    for i in range(k):
        ans*=n-i
        ans/=i+1
    return ans

def binomial_pmf_cdf(n: int, p: float, k: int) -> dict:
    """
    Returns a dictionary with pmf and cdf.
    """
    # Write code here
    ans={}
    
    pmf=nCr(n,k)*pow(p,k)*pow(1-p,n-k)
    cdf=0
    for i in range(k+1):
        cdf+=nCr(n,i)*pow(p,i)*pow(1-p,n-i)

    ans["pmf"]=pmf
    ans["cdf"]=cdf

    return ans