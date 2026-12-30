import numpy as np

def matrix_normalization(
    matrix: list[list[float]] | np.ndarray,
    axis: int | None = None,
    norm_type: str = "l2",
) -> np.ndarray:
    arr = np.asarray(matrix, dtype=float)
    
    # Validate inputs
    if arr.ndim != 2:
        raise ValueError("Input must be a 2D matrix.")
    if axis not in (None, 0, 1):
        raise ValueError("Axis must be None, 0, or 1.")
    
    # Compute the norm along the specified axis
    if norm_type == "l2":
        norms = np.sqrt(np.sum(arr ** 2, axis=axis, keepdims=True))
    elif norm_type == "l1":
        norms = np.sum(np.abs(arr), axis=axis, keepdims=True)
    elif norm_type == "max":
        norms = np.max(np.abs(arr), axis=axis, keepdims=True)
    else:
        raise ValueError(f"Unsupported norm_type: {norm_type}")
    
    # Safely handle zero-magnitude slices (avoid division by zero)
    safe_norms = np.where(norms == 0, 1.0, norms)
    
    return arr / safe_norms
