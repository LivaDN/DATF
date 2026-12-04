import numpy as np
from collections.abc import Callable

#def normal(rng:np.random.Generator, mu: int, sigma:int, size:int)->np.ndarray:
#    """A function that samples numbers from a normal distribution"""
#    return rng.normal(mu, sigma, size)

#def poisson(rng:np.random.Generator, lamda:int, size: int) -> np.ndarray:
  #  """A function that samples numbers from a poisson distribution"""
 #   return rng.poisson(lamda,size)


#I want to make a function that makes montecarlo error propagation
def montecarlo(rng, inputs:list, function: Callable, sample_size: int) -> np.ndarray:
    """This function propagates errors via the montecarlo method based on the given input distribution 
    and function
    
    Arguments in the function:
    rng: Random Number Generator
    input: The input distribution for the error propagation
    function: The function which the data is expected to follow
    sample_size: Number of samples which are generated
    
    Returns: Arrays with the propagated errors and values"""

    results = []

    for item in inputs:
        distribution = inputs[0] 

        if distribution == "constant":
            values = np.full(sample_size, item[1])

        elif distribution == "normal":
            distribution, mu, sigma = item
            values = rng.normal(mu, sigma, sample_size)

        elif distribution == "poisson":
            distribution, lam = item
            values = rng.poisson(lam, sample_size)

        elif distribution == "empirical":
            distribution, data = item
            values = rng.choice(data, sample_size)














