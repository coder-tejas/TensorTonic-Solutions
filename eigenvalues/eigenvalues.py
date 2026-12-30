import numpy as np

def calculate_eigenvalues(matrix: list) -> np.ndarray:
    A = np.asarray(matrix,dtype=float)
    if A.ndim!=2 or A.shape[0] != A.shape[1]:
        raise ValueError("error")
    return np.sort(np.linalg.eigvals(A).real)