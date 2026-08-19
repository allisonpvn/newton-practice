def derivative (f, x, epsilon=0.05):
    '''Approximates the first derivative of a function at a starting x-value

    Parameters:
        f (function): The function we are differenciating
        x (float): The stating x-value
        epsilon (float): The small step used to approximate the derivative.
            Defaults to 0.05.

    Returns:
        float: The approximate value of the first derivative
    '''
    return (f(x+epsilon) - f(x))/epsilon

def second_derivative(f, x, epsilon=0.05):
    '''Approximates the second derivative of a function at a starting x-value

    Parameters:
        f (function): The function we are differenciating
        x (float): The stating x-value
        epsilon (float): The small step used to approximate the derivative.
            Defaults to 0.05.

    Returns:
        float: The approximate value of the second derivative
    '''
    return (derivative(f, x+epsilon) - derivative(f, x))/epsilon
    
def function(x, f):# x is the starting value
    '''Uses Newton's method seen in class to find a critical point of a function given a starting value.

    Parameters:
        x (float): The starting x-value
        f (function): The function being analyzed

    Returns:
        float: The point at which the first derivative
    of a function is approximately zero.
    '''
    first = derivative(f, x)
    second = second_derivative(f, x)
    x_t = x
    x_t_1 = x - (first/second)
    
    while (x_t - x_t_1) >= 0.1:
        first = derivative(f, x_t_1)
        second = second_derivative(f, x_t_1)
        x_t = x_t_1
        x_t_1 = x_t - (first/second)

    return x_t_1

#function(1, lambda x: x**2)


