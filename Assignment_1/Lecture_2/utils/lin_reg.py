# Computes equation to get the values of coefficient K and M in y = kx + m
def lin_reg(xs: list[float], ys: list[float]):

    # Stores the length of x list
    n = len(xs)

    # Checks if X list and Y list has the same length
    if n != len(ys):
        raise ValueError("The size of Ys and Xs are not the same")

    # Checks if the length of the list is less than 2 points
    if n < 2:
        raise ValueError("need at least 2 points for regression")

    # Stores data
    Sx = 0
    Sy = 0
    Sxx = 0
    Sxy = 0

    # Loops through the list
    for i in range(n):

        # Gets x and y from list
        x = xs[i]
        y = ys[i]

        # Sum each x and y
        Sx += x
        Sy += y
        Sxx += x ** 2
        Sxy += x * y

    # Calculates dominator
    dom = n * Sxx - Sx * Sx

    # Calculates K (Slope)
    k = round((n * Sxy - Sx * Sy) / dom, 3)

    # Calculates m (Intercept)
    m = round((Sxx * Sy - Sx * Sxy) / dom, 3)

    # Returns y = kx + m where k and m are known
    return k, m
