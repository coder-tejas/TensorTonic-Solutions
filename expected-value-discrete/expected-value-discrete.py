import numpy as np

def expected_value_discrete(x: list, p: list) -> float:
    return float(sum(x * p for x,p in zip(x,p)))