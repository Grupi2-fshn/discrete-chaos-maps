import sys
import os
import numpy as np

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.analysis.lyapunov import calculate_lyapunov
from src.visualization.bifurcation import plot_lyapunov

def main():
    print("="*50)
    print("Duke skanuar eksponentin e Ljapunovit për r: 2.5 -> 4.0...")
    
    r_values = np.linspace(2.5, 4.0, 1000)
    lyapunov_values = []
    
    for r in r_values:
        lyap = calculate_lyapunov(r, 0.5, 500, n_transient=500)
        lyapunov_values.append(lyap)
        
    plot_lyapunov(r_values, lyapunov_values, 'results/figures/eksponenti_ljapunov.png')
    
    print("[Sukses] Grafiku i Ljapunovit u ruajt në 'results/figures/eksponenti_ljapunov.png'")
    print("Shënim për analizën: Shikoni se si pikat ku grafiku del sipër zeros (kaos)")
    print("përputhen ekzaktësisht me zonat e errëta te diagrami i bifurkacionit!")
    print("="*50)

if __name__ == '__main__':
    main()