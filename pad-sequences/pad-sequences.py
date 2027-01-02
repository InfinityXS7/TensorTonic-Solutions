
import numpy as np

def pad_sequences(seqs: list, pad_value: int = 0, max_len: int | None = None) -> np.ndarray:
    if len(seqs) == 0:
        return np.empty((0, 0), dtype=int)

    max_lent = 0

    for i in range(len(seqs)):
        max_lent = max(max_lent, len(seqs[i]))

    if max_len is None:
        max_len = max_lent

    ans = []

    for i in range(len(seqs)):
        temp = seqs[i][:max_len]

        while len(temp) < max_len:
            temp.append(pad_value)

        ans.append(temp)

    return np.array(ans)
