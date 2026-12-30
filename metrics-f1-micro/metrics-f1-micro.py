def f1_micro(y_true: list[int], y_pred: list[int]) -> float:
    """
    Returns the micro-averaged F1 score as a Python float. Rounding to four decimals is optional.
    """
    tp = 0
    fp = 0
    fn = 0

    classes = set(y_true) | set(y_pred)

    for c in classes:
        for i in range(len(y_true)):
            if y_true[i] == c and y_pred[i] == c:
                tp += 1
            elif y_true[i] != c and y_pred[i] == c:
                fp += 1
            elif y_true[i] == c and y_pred[i] != c:
                fn += 1

    if 2 * tp + fp + fn == 0:
        return 0.0

    return (2 * tp) / (2 * tp + fp + fn)