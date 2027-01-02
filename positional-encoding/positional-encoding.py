
import numpy as np

def positional_encoding(seq_len: int, d_model: int, base: float = 10000.0) -> np.ndarray:
    ans = np.zeros((seq_len, d_model))

    for i in range(seq_len):
        for j in range(d_model):
            if j % 2 == 0:
                ans[i][j] = np.sin(i / base**(j / d_model))
            else:
                ans[i][j] = np.cos(i / base**((j-1) / d_model))

    return ans
