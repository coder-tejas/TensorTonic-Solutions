import math

def binomial_pmf_cdf(n: int, p: float, k: int) -> dict:
    def calc_pmf(i:int)->float:
        return math.comb(n, i) * (p ** i) * ((1.0 - p) ** (n - i))
    pmf = float(calc_pmf(k))
    cdf = float(sum(calc_pmf(i) for i in range(k+1)))
    return {
        "pmf":pmf,
        "cdf" : cdf
    }