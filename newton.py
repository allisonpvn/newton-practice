def derivative (f, x, epsilon=0.05):
    return (f(x+epsilon) - f(x))/epsilon
    
def function(x, f):# x is the starting value
    first = derivative(f, x)
    second = derivative(first, x)
    x_t = x
    x_t_1 = x - (first/second)
    
    while (x_t - x_t_1) <= 0.1:
        first = derivative(first)
        second = derivative(second)
        x_t = x_t_1
        x_t_1 = x_t - (first/second)

    return (x_t - x_t_1)

#function(1, lambda x: x**2)