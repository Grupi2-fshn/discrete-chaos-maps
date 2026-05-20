# Projekti 3: Harta Logjistike, Diagrami i Bifurkacionit dhe Eksponenti Ljapunov

**Studenti:** Memo Kojdheli  
**Grupi:** Grupi 2  
**Lënda:** Modelim në Fizikë  

## 1. Përshkrimi i Modelit
Ky projekt fokusohet në studimin e sistemeve dinamike diskrete jolineare dhe kalimin e tyre drejt sjelljes kaotike përmes rrugës së dyfishimit të periudhës. Modeli kryesor i analizuar është **Harta Logjistike**, e cila krahasohet me **Hartën e Tendës (Tent Map)** për të ilustruar vetitë universale të kaosit deterministik.

## 2. Formulimi Matematikor

Ekuacioni i diferencës për Hartën Logjistike është:
$$x_{n+1} = r x_n (1 - x_n), \quad 0 < x_n < 1$$

Për të matur shkallën e kaosit dhe ndjeshmërinë ndaj kushteve fillon llogaritet **Eksponenti i Ljapunovit** ($\lambda$) përmes formulës:
$$\lambda = \lim_{N \to \infty} \frac{1}{N} \sum_{n=1}^{N} \ln |r(1 - 2x_n)|$$

* Kur $\lambda < 0$, sistemi konvergjon drejt një pike fikse ose orbite periodike (stabilitet).
* Kur $\lambda > 0$, sistemi shfaq ndjeshmëri ekstreme ndaj kushteve fillon, duke treguar praninë e kaosit deterministik.

## 3. Struktura e Repozitorit
Sipas strukturës së këshilluar akademike, kodi është organizuar si më poshtë:
* `src/models/`: Implementimi i pavarur i `logistic_map.py` dhe `tent_map.py`.
* `src/analysis/`: Llogaritja e eksponentit të Ljapunovit (`lyapunov.py`).
* `src/visualization/`: Ndërtimi i grafikëve të orbitave, bifurkacionit dhe $\lambda(r)$ (`bifurcation.py`).
* `scripts/`: Skriptet ekzekutuese `make_bifurcation.py` dhe `scan_lyapunov.py`.
* `results/figures/`: Grafikët e gjeneruar shkencorë.

## 4. Ekzekutimi i Simulimit
Instaloni varësitë dhe ekzekutoni skriptet:
```bash
pip install -r requirements.txt
python scripts/make_bifurcation.py
python scripts/scan_lyapunov.py