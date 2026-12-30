import numpy as np

def covariance_matrix(X: list) -> np.ndarray:
    X_arr = np.asarray(X,dtype=float)
    n_samples = X_arr.shape[0]

    X_centered = X_arr - np.mean(X_arr,axis=0)

    cov_matrix = (X_centered.T @ X_centered)/(n_samples-1)
    return cov_matrix