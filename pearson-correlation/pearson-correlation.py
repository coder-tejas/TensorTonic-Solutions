import numpy as np

def pearson_correlation(X: list) -> np.ndarray:
    X_arr = np.asarray(X, dtype=float)
    n_samples = X_arr.shape[0]
    
    # 1. Center features and compute sample covariance matrix (d x d)
    X_centered = X_arr - np.mean(X_arr, axis=0)
    cov_matrix = (X_centered.T @ X_centered) / (n_samples - 1)
    
    # 2. Extract feature standard deviations from the diagonal of Σ
    std_devs = np.sqrt(np.diag(cov_matrix))
    
    # 3. Compute outer product σ_i * σ_j (d x d)
    denom = np.outer(std_devs, std_devs)
    
    # 4. Divide Σ_ij by (σ_i * σ_j), setting zero-variance pairs (including diagonal) to NaN
    with np.errstate(divide="ignore", invalid="ignore"):
        corr_matrix = np.where(denom == 0, np.nan, cov_matrix / denom)
        
    return corr_matrix