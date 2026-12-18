import numpy as np
from collections.abc import Callable

#I want to make a function that makes montecarlo error propagation
def montecarlo(rng: np.random.Generator, inputs:list[tuple], function: Callable, sample_size: int) -> np.ndarray:
        """This function propagates errors via the montecarlo method based on the given input distribution 
    and function
    
    Arguments in the function:
        rng(np.random.Generator): Random number generator for sampling
        
        input(list[tuple]): The input distribution for the error propagation
                            Supported distributions: 
                            ("constant", value): One value for all samples

                            ("normal", mu, sigma): A normal distribution with mu as 
                            the mean and sigma as the standard deviation

                            ("poisson", lam): A poisson distribution with parameter lamda

                            ("empirical", data): A distribution with random samples from the data
                                                set given



        function(Callable): The function that uses the generated samples as input
        sample_size(int): Number of samples which are generated
    
    Returns: Arrays with the propagated errors and values
    
    
    Raises: ValueError: Unknown distribution input. 
            Distribution need to be "normal, constant, poisson or empirical".
            
    Example: 

            def range(v:float, theta:float) -> float:
    
            g = 9.82 #m/s^2
            theta_rad = np.deg2rad(theta)
            return = (v**2 / g) * np.sin(2 * theta_rad)
   
           
            inputs = [("normal", 10, 0.1), ("normal", 35, 1) ]
            rng = np.random.default_rng(42)
            results = montecarlo(rng, inputs, range, 10000) 
                 
                     """

        results = []

        for item in inputs:
            distribution = item[0] 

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

            elif distribution == "uniform":
                distribution, minimum, maximum = item
                values = rng.uniform(minimum, maximum, sample_size)

            else:
                raise ValueError(f"Unknown distribution input: {distribution}")

            results.append(values)

        montecarlo_values = function(*results)
        return montecarlo_values





















