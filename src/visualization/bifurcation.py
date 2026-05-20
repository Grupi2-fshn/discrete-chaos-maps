import matplotlib.pyplot as plt
import numpy as np

def plot_orbits(orbits_data, output_path):
    """Vizatimi i 4 orbitave bazë (Eksperimenti minimal)."""
    plt.figure(figsize=(12, 8))
    for i, (r, orbit) in enumerate(orbits_data.items(), 1):
        plt.subplot(2, 2, i)
        plt.plot(orbit[:50], 'o-', markersize=4, color='teal')
        plt.title(f"Orbita për r = {r}", fontweight='bold')
        plt.xlabel("Iterimi n")
        plt.ylabel("x_n")
        plt.grid(True, linestyle='--', alpha=0.6)
    plt.tight_layout()
    plt.savefig(output_path, dpi=300)
    plt.close()

def plot_bifurcation(r_values, x_bifurcation, output_path):
    """Vizatimi i diagramit të bifurkacionit."""
    plt.figure(figsize=(10, 6))
    plt.plot(r_values, x_bifurcation, ',k', alpha=0.25) # ',k' vizaton pika të zeza shumë të vogla
    plt.title("Diagrami i Bifurkacionit - Harta Logjistike", fontsize=14, fontweight='bold')
    plt.xlabel("Parametri r", fontsize=12)
    plt.ylabel("Gjendja Asimptotike (x)", fontsize=12)
    plt.tight_layout()
    plt.savefig(output_path, dpi=300)
    plt.close()

def plot_lyapunov(r_values, lyapunov_values, output_path):
    """Vizatimi i eksponentit të Ljapunovit përgjatë r."""
    plt.figure(figsize=(10, 4))
    plt.plot(r_values, lyapunov_values, color='crimson', linewidth=1)
    plt.axhline(0, color='black', linestyle='--', linewidth=1.5) # Vija ndarëse për kaosin
    plt.title("Eksponenti i Ljapunovit", fontsize=14, fontweight='bold')
    plt.xlabel("Parametri r", fontsize=12)
    plt.ylabel("Eksponenti Ljapunov", fontsize=12)
    plt.grid(True, linestyle='--', alpha=0.5)
    plt.tight_layout()
    plt.savefig(output_path, dpi=300)
    plt.close()