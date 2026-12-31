import numpy as np

def sample_var_std(x: list) -> dict:
    """
    Returns a dictionary with variance and standard_deviation.
    """
    # Write code here
    smean=np.mean(x)
    var=0.0
    for i in range (len(x)):
        var+=(x[i]-smean)**2
    var=var/(len(x)-1)
    std=var**0.5
    ans=dict()
    ans["variance"]=var
    ans["standard_deviation"]=std
    return ans
    pass