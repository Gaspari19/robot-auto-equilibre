"""
Paramètres du robot auto-équilibré (pendule inversé sur roue)

Auteur : Gaspari
Projet : Self-balancing robot
"""

import numpy as np

# ==========================================================
# PARAMÈTRES MÉCANIQUES
# ==========================================================

# Masse de la base (roues + châssis)
Me = 0.5  # kg

# Masse du pendule (corps du robot)
m = 0.3  # kg

# Distance axe roue → centre de masse
l = 0.12  # m

# Moment d’inertie du pendule
I = 0.002  # kg.m^2

# Gravité
g = 9.81  # m/s^2

# Frottement visqueux
b = 0.05  # N.s/m

# ==========================================================
# PARAMÈTRES SIMULATION
# ==========================================================

Te = 1e-5     # pas de temps (s)
T_sim = 5.0     # durée simulation (s)

# ==========================================================
# CONDITIONS INITIALES
# ==========================================================

init_x = 0.0
init_x_dot = 0.0
init_theta = np.deg2rad(5)   # inclinaison initiale
init_theta_dot = 0.0

# ==========================================================
# COMMANDE (pour plus tard)
# ==========================================================

U = 0.0  # force appliquée (pour simulateur physique seul)

# ==========================================================
# PARAMÈTRES MOTEUR DC
# ==========================================================

R_moteur = 2.85          # résistance d'induit [Ohm]
L_moteur = 3.73e-4      # inductance d'induit [H]

Ke = 3.69e-2            # constante de force contre-électromotrice [V.s/rad]
Kt = 3.69e-2            # constante de couple [N.m/A]

J_moteur = 0.0027       # inertie du moteur [kg.m^2]
f_moteur = 3.85e-3      # frottement visqueux moteur [N.m.s/rad]

Ng = 1.0                # rapport de réduction
R_roue = 0.05           # rayon de la roue [m]

V_max = 12.0            # tension max moteur [V]

init_courant = 0.0      # courant initial [A]
init_omega_m = 0.0      # vitesse moteur initiale [rad/s]
init_phi_m = 0.0        # angle moteur initial [rad]