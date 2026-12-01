import numpy as np

def normal(rng:np.random.Generator, mu: int, sigma:int, size:int)->np.ndarray:
    """A function that samples numbers from a normal distribution"""
    return rng.normal(mu, sigma, size)

def poisson(rng:np.random.Generator, lamda:int, size: int) -> np.ndarray:
    """A functions that samples numbers from a poisson distribution"""
    return rng.poisson(lamda,size)


