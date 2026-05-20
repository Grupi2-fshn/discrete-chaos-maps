import sys
import os
import numpy as np

# Lidhja me dosjen src
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.models.logistic_map import generate_logistic_orbit, logistic_equation
from src.visualization.bifurcation import plot_bifurcation, plot_orbits

def main():
    print("="*50)
    print("1. Duke gjeneruar orbitat për r = 2.8, 3.2, 3.5, 3.9...")
    
    r_test = [2.8, 3.2, 3.5, 3.9]
    orbits = {r: generate_logistic_orbit(r, 0.5, 100) for r in r_test}
    plot_orbits(orbits, 'results/figures/orbitat.png')
    
    print("2. Duke gjeneruar diagramin e bifurkacionit (r: 2.5 -> 4.0)...")
    # Përdorim vektorizim (Numpy) për ta bërë llogaritjen tepër të shpejtë
    n_iter = 1000
    last = 100 # Mbajmë vetëm 100 iterimet e fundit (heqim kalimtaret)
    r_values = np.linspace(2.5, 4.0, 10000)
    x = 1e-5 * np.ones_like(r_values)
    
    r_plot = []
    x_plot = []
    
    for i in range(n_iter):
        x = logistic_equation(r_values, x)
        if i >= (n_iter - last):
            r_plot.extend(r_values)
            x_plot.extend(x)
            
    plot_bifurcation(r_plot, x_plot, 'results/figures/diagrami_bifurkacionit.png')
    
    print("[Sukses] Grafikët u ruajtën në dosjen 'results/figures/'")
    print("="*50)

if __name__ == '__main__':
    main()