import numpy as np

def tent_equation(mu, x):
    """Ekuacioni i hartës së tendës (Tent map)."""
    return mu * np.minimum(x, 1.0 - x)

def generate_tent_orbit(mu, x0, n_iter):
    """Gjeneron orbitën për hartën e tendës."""
    x = np.zeros(n_iter)
    x[0] = x0
    for i in range(1, n_iter):
        x[i] = tent_equation(mu, x[i-1])
    return x