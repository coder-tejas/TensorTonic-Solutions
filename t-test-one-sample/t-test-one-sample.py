import numpy as np

def t_test_one_sample(x: list, mu0: float) -> float:
    arr = np.asarray(x, dtype=float)
    n = arr.size
    mean = np.mean(arr)
    diff = mean - mu0
    s = np.std(arr, ddof=1)

    if s == 0.0:
        if diff == 0.0:
            return 0.0
        return float(np.copysign(np.inf, diff))

    se = s / np.sqrt(n)
    return float(diff / se)
