import numpy as np
from collections.abc import Callable
from Liva.kinds import *

#I want to make a function that makes montecarlo error propagation
def montecarlo(rng: np.random.Generator, inputs:list[Normal | Poisson | Uniform | Empirical| Model | Constant], function: Callable, sample_size: int) -> np.ndarray:
        """This function propagates errors via the montecarlo method based on the given input distribution 
    and function
    
    Arguments in the function:
        rng(np.random.Generator): Random number generator for sampling
        
        input(list[Classes]): The input distribution for the error propagation
                            

        function(Callable): The function that uses the generated samples as input
        sample_size(int): Number of samples which are generated
    
    Returns: Arrays with the propagated errors and values
    

    Example: 

           
                 
                     """

        results = []
   

        for i in range(sample_size):
                sample_list = []
                for input in inputs:
                        sample = input.sample(rng)
                        sample_list.append(sample)
                montecarlo_values = function(*results)
                results.append(montecarlo_values)
        return results





















