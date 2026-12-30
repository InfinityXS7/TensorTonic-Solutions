import numpy as np

def manhattan_distance(x: list, y: list) -> float:
    """
    Returns the Manhattan distance as a Python float.
    """
    # Write code here
    ans=0.0
    for i in range(len(x)):
        ans+=(abs(x[i]-y[i]))
    return ans
    pass