"""
test_moteur.py

Test du modèle moteur DC.

Ce test permet de vérifier :
    - l'évolution du courant moteur,
    - l'évolution de la vitesse angulaire,
    - l'évolution de l'angle moteur,
    - le couple moteur produit,
    - la force transmise à la roue.
"""

import numpy as np
import matplotlib.pyplot as plt

import param
import moteur


# ==========================================================
# INITIALISATION
# ==========================================================

Te = param.Te
T_sim = 0.5
N = int(T_sim / Te)

# Tension constante appliquée au moteur
V = 6.0  # volts

# Couple résistant externe
C_r = 0.0  # N.m

# États initiaux du moteur
i = param.init_courant
omega_m = param.init_omega_m
phi_m = param.init_phi_m


# ==========================================================
# TABLEAUX DE STOCKAGE
# ==========================================================

temps = np.zeros(N)
courant_data = np.zeros(N)
omega_data = np.zeros(N)
phi_data = np.zeros(N)
couple_data = np.zeros(N)
force_data = np.zeros(N)
tension_data = np.zeros(N)


# ==========================================================
# BOUCLE DE SIMULATION
# ==========================================================

for k in range(N):

    # Temps courant
    t = k * Te

    # Mise à jour du moteur
    i, omega_m, phi_m, C_m, F = moteur.mettre_a_jour_moteur(
        V=V,
        i=i,
        omega_m=omega_m,
        phi_m=phi_m,
        Te=Te,
        params=param,
        C_r=C_r
    )

    # Sauvegarde des résultats
    temps[k] = t
    courant_data[k] = i
    omega_data[k] = omega_m
    phi_data[k] = phi_m
    couple_data[k] = C_m
    force_data[k] = F
    tension_data[k] = V


# ==========================================================
# AFFICHAGE TERMINAL
# ==========================================================

print("===== RÉSULTATS FINAUX DU TEST MOTEUR =====")
print(f"Courant final        : {courant_data[-1]:.4f} A")
print(f"Vitesse finale       : {omega_data[-1]:.4f} rad/s")
print(f"Angle final          : {phi_data[-1]:.4f} rad")
print(f"Couple final         : {couple_data[-1]:.4f} N.m")
print(f"Force finale         : {force_data[-1]:.4f} N")


# ==========================================================
# GRAPHIQUES
# ==========================================================

plt.figure()
plt.plot(temps, courant_data)
plt.xlabel("Temps (s)")
plt.ylabel("Courant moteur (A)")
plt.title("Évolution du courant moteur")
plt.grid(True)
plt.show()

plt.figure()
plt.plot(temps, omega_data)
plt.xlabel("Temps (s)")
plt.ylabel("Vitesse moteur (rad/s)")
plt.title("Évolution de la vitesse angulaire du moteur")
plt.grid(True)
plt.show()

plt.figure()
plt.plot(temps, couple_data)
plt.xlabel("Temps (s)")
plt.ylabel("Couple moteur (N.m)")
plt.title("Évolution du couple moteur")
plt.grid(True)
plt.show()

plt.figure()
plt.plot(temps, force_data)
plt.xlabel("Temps (s)")
plt.ylabel("Force roue-sol (N)")
plt.title("Force transmise par le moteur à la roue")
plt.grid(True)
plt.show()

plt.figure()
plt.plot(temps, phi_data)
plt.xlabel("Temps (s)")
plt.ylabel("Angle moteur (rad)")
plt.title("Position angulaire du moteur")
plt.grid(True)
plt.show()