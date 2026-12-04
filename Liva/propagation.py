import numpy as np
from collections.abc import Callable

def normal(rng:np.random.Generator, mu: int, sigma:int, size:int)->np.ndarray:
    """A function that samples numbers from a normal distribution"""
    return rng.normal(mu, sigma, size)

def poisson(rng:np.random.Generator, lamda:int, size: int) -> np.ndarray:
    """A function that samples numbers from a poisson distribution"""
    return rng.poisson(lamda,size)

def montecarlo()


