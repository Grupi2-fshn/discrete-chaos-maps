import numpy as np

def logistic_equation(r, x):
    """Ekuacioni bazë i hartës logjistike."""
    return r * x * (1.0 - x)

def generate_logistic_orbit(r, x0, n_iter):
    """Gjeneron orbitën x_n për një numër të caktuar iterimesh."""
    x = np.zeros(n_iter)
    x[0] = x0
    for i in range(1, n_iter):
        x[i] = logistic_equation(r, x[i-1])
    return x