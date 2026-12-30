import numpy as np

def entropy_node(y: list[int]) -> float:
    """
    Returns the Shannon entropy as a Python float.
    """
    import math
    count=dict()
    for i in range (len(y)):
        if(y[i] not in count.keys()):
            count[y[i]]=1
        else:
            count[y[i]]+=1
    n=len(y)
    sum=0.0
    for i in count.keys():
        p=count[i]/n
        sum+=p*math.log2(p)
    return (-1)*sum
    # Write code here
    pass