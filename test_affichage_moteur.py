"""
test_affichage_moteur.py

Test de l'affichage avec le modèle moteur.

Objectif :
    - supprimer le déplacement fictif sinusoidal,
    - utiliser moteur.py pour faire tourner la roue,
    - déduire le déplacement horizontal de la roue,
    - afficher le robot avec une rotation cohérente.

Ce test ne fait pas encore la régulation.
Il ne simule pas encore le pendule complet.
"""

import pygame
import numpy as np

import affichage
import moteur
import param


# ==========================================================
# INITIALISATION DE LA FENÊTRE
# ==========================================================

screen, clock = affichage.initialiser_fenetre(
    largeur=800,
    hauteur=600,
    titre="Test affichage avec moteur DC"
)


# ==========================================================
# PARAMÈTRES DE SIMULATION
# ==========================================================

# Temps initial
t = 0.0

# Pas de simulation moteur
Te = param.Te

# Longueur axe roue -> centre de masse
l = 0.52

# Rayon réel de la roue
R_roue = param.R_roue


# ==========================================================
# ÉTATS INITIAUX DU MOTEUR
# ==========================================================

i = param.init_courant
omega_m = param.init_omega_m
phi_m = param.init_phi_m


# ==========================================================
# ÉTATS INITIAUX DE LA ROUE / ROBOT
# ==========================================================

# Position horizontale de la roue
x_w = 0.0

# Angle fictif du robot
# Ici, on impose une oscillation artificielle de +/- 10 degrés
theta = np.deg2rad(100) * np.sin(2 * np.pi * 0.005 * t)

# Couple résistant externe
C_r = 0.0


# ==========================================================
# COMMANDE MOTEUR
# ==========================================================

# Tension appliquée au moteur
V = 6.0


# ==========================================================
# BOUCLE PRINCIPALE
# ==========================================================

running = True

while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    for _ in range(1000):

        i, omega_m, phi_m, C_m, F = moteur.mettre_a_jour_moteur(
            V=V,
            i=i,
            omega_m=omega_m,
            phi_m=phi_m,
            Te=Te,
            params=param,
            C_r=C_r
        )

        t += Te

    phi_roue = phi_m / param.Ng
    x_w = R_roue * phi_roue

    affichage.mettre_a_jour_affichage(
        screen=screen,
        t=t,
        x_w=x_w,
        theta=theta,
        l=l,
        phi_roue=phi_roue
    )

    clock.tick(60)

# ==========================================================
# FERMETURE PROPRE
# ==========================================================

pygame.quit()