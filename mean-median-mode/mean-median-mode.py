from collections import Counter
import numpy as np
import statistics as st

def mean_median_mode(x: list) -> dict:
    """
    Returns a dictionary with mean, median, and mode.
    """
    mean = float(st.mean(x))
    median = float(st.median(x))
    mode = float(min(st.multimode(x)))
    return {"mean":mean,"median":median,"mode":mode}
    