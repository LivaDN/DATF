# A Python Package for Ease-of-use Uncertainty Propagation

I made this for the mandatory assignment :)

## Why this exists
My package is made for doing error propagation with monte carlo simulation.
I allows the user to just define the type of distribution which the samples should be drawn from and 
define which function should be applied for the error propagation. 

## Installation
Install all files in the src/ and also the pyproject.toml.

## Main API
Input types: The package supports five distributions:

- constant: A fixed value for every sample.

- normal: Samples from a normal distribution using a mean and standard deviation.

- poisson: Samples from a Poisson distribution using λ.

- uniform: Samples between a minimum and maximum value.

- empirical: Samples randomly from a user-provided dataset.

Propagation function: The montecarlo() function performs monte carlo error propagation:
- Takes a random number generator, input distributions, a mathematical function, and a sample size.
- Generates random samples for each input variable.
- Passes the samples to the user-defined function.
- Returns an array of output values that can be analysed to estimate the propagated uncertainty.

## Example


            from Liva.propagation import montecarlo
            
            #Finding the range of a canonball

            def range(v:float, theta:float) -> float:
    
            g = 9.82 #m/s^2
            theta_rad = np.deg2rad(theta)
            return = (v**2 / g) * np.sin(2 * theta_rad)
   
           
            inputs = [("normal", 10, 0.1), ("normal", 35, 1) ]
            rng = np.random.default_rng(42)
            results = montecarlo(rng, inputs, range, 10000) 
                 
                    
