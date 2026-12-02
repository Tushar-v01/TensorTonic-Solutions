import numpy as np

def cosine_similarity(a: list, b: list) -> float:
    """
    Returns the cosine similarity as a Python float.
    """
    # Write code here
    # arr_a=np.array(a,dtype=float)
    # arr_b=np.array(b,dtype=float)

    # dot=np.dot(a,b)

    # norm_a=np.linalg.norm(arr_a)
    # norm_b=np.linalg.norm(arr_b)

    # if norm_a==0 or norm_b==0:
    #     return 0.0

    # return float(dot/(norm_a*norm_b))

    #Without library
    arr_a=np.array(a,dtype=float)
    arr_b=np.array(b,dtype=float)

    dot=0.0
    norm_a=0.0
    norm_b=0.0
    
    for i in range(len(arr_a)):
        dot+=arr_a[i]*arr_b[i]
        norm_a+=arr_a[i]*arr_a[i]
        norm_b+=arr_b[i]*arr_b[i]

    norm_a=norm_a**0.5
    norm_b=norm_b**0.5

    # print(dot)
    
    if norm_a==0 or norm_b==0:
        return 0.0

    return float(dot/(norm_a*norm_b))
    