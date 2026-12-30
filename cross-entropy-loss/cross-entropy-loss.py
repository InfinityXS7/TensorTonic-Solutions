import numpy as np

def cross_entropy_loss(y_true: list[int], y_pred: list[list[float]]) -> float:
    """
    Returns the mean multiclass cross-entropy loss as a Python float.
    """
    # Write code here
    total = 0.0

    for i in range(len(y_true)):
        p = y_pred[i][y_true[i]]
        total += -np.log(p)

    return float(total / len(y_true))
    pass