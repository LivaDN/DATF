# definition of a possion class 
import numpy as np
from collections.abc import Callable
from typing import Any


class Normal:
    def __init__(self, mean: float, std: float) -> None:
        # store mean and std as attributes
        self.mean = mean 
        self.std = std

    def sample(self, rng: np.random.Generator) -> float:
        """This function returns a normal distributed value"""
        # draw random numbers using the provided mean and std by calling the `sample` method
        return rng.normal(self.mean, self.std)


class Poisson:
    def __init__(self, lam: float) -> None:
        
        self.lam = lam 
    

    def sample(self, rng: np.random.Generator) -> float:
        """This function returns a poisson distributed value"""
        return rng.poisson(self.lam)


class Uniform:
    def __init__(self, low: float, high:float ) -> None:
        
        self.low = low
        self.high = high
    

    def sample(self, rng: np.random.Generator) -> float:
        """This function returns a uninformly distributed value"""

        return rng.uniform(self.low, self.high)


class Empirical:
    def __init__(self, data: list) -> None:
        self.data = data

    def sample(self, rng: np.random.Generator) -> float:
        """This function returns a randomly sampled value from the dataset"""
        return rng.choice(self.data)


class Constant:
    def __init__(self, value: float) -> None:
        self.value = value

    def sample(self, rng: np.random.Generator) -> float:
        """This function returns a constant value"""
        return self.value


class RandomInput:
    """Basic class for representing random variables""" 
    def sample(self, rng: np.random.Generator) -> Any:
        ... #Unspecified input


class Model(RandomInput): # By putting `RandomInput` in () we indicate to python that `Model` must follow its blueprint
                          # This is called "inheritance"; `Model` is now a daugther class of `RandomInput`
                          #   and we can use `RandomInput` when we type hint it. 
    def __init__(self, model: Callable[[np.random.Generator], Any]) -> None:
        self.model = model 

    def sample(self, rng: np.random.Generator) -> Any:
        return self.model(rng) # when asking for a random number, return call the provided model function









