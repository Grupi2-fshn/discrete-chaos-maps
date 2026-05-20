import numpy as np
from src.models.logistic_map import generate_logistic_orbit

def calculate_lyapunov(r, x0, n_iter, n_transient=1000):
    """Llogarit eksponentin e Ljapunovit duke hequr iterimet kalimtare."""
    total_iter = n_iter + n_transient
    x = generate_logistic_orbit(r, x0, total_iter)
    
    x_stable = x[n_transient:]
    
    derivati = np.abs(r * (1.0 - 2.0 * x_stable))
    
    derivati[derivati == 0] = 1e-10
    
    lyapunov_exp = np.mean(np.log(derivati))
    return lyapunov_exp