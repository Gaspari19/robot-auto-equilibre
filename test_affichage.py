"""
test_affichage.py

Test simple du module affichage.py.

Ce test ne simule pas encore la vraie dynamique physique.
Il sert seulement à vérifier :
    - l'ouverture de la fenêtre,
    - le dessin de la roue,
    - le dessin du corps du robot,
    - la rotation visuelle de la roue,
    - l'affichage des informations.
"""

import pygame
import numpy as np
import affichage


# ==========================================================
# INITIALISATION
# ==========================================================

screen, clock = affichage.initialiser_fenetre(
    largeur=800,
    hauteur=600,
    titre="Test affichage robot auto-équilibré"
)

# Temps initial
t = 0.0

# Pas de temps fictif pour l'animation
dt = 0.01

# Position horizontale de la roue
x_w = 0.0

# Longueur axe roue -> centre de masse
l = 0.52

# Variable de boucle
running = True


# ==========================================================
# BOUCLE PRINCIPALE
# ==========================================================

while running:

    # Gestion des événements clavier / fenêtre
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False
    
    # Déplacement fictif de la roue gauche-droite
    x_w = 0.5 * np.sin(2 * np.pi * 0.2 * t)


    # Angle fictif du robot
    # Ici, on impose une oscillation artificielle de +/- 10 degrés
    theta = np.deg2rad(10) * np.sin(2 * np.pi * 0.5 * t)

    # Rotation fictive de la roue
    phi_roue = x_w / 0.05

    # Mise à jour de l'affichage
    affichage.mettre_a_jour_affichage(
        screen=screen,
        t=t,
        x_w=x_w,
        theta=theta,
        l=l,
        phi_roue=phi_roue
    )

    # Avancement du temps fictif
    t += dt

    # Limitation à 60 images par seconde
    clock.tick(60)


# Fermeture propre de Pygame
pygame.quit()