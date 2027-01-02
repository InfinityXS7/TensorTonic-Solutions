
import numpy as np

def apply_homogeneous_transform(T: list, points: list) -> np.ndarray:
    """
    Returns transformed points with shape (3,) or (N, 3).
    """
    ans = []
    T = np.array(T)
    points = np.array(points)

    if points.ndim == 1:
        points = [points]

    for point in points:
        ph = np.append(point, 1)
        ph = T @ ph
        ans.append(ph[:3])

    if len(ans) == 1:
        return np.array(ans[0])

    return np.array(ans)
