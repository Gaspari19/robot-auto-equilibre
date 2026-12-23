"""
affichage.py

Module responsable de l'affichage du robot auto-équilibré.

Ce module :
    - initialise la fenêtre Pygame,
    - dessine le sol,
    - dessine la roue,
    - dessine le corps du robot,
    - affiche les informations de simulation.

Auteur : Gaspari
Projet : Robot auto-équilibré
"""

import pygame
import numpy as np


# ==========================================================
# COULEURS RGB
# ==========================================================

BLANC = (255, 255, 255)
NOIR = (0, 0, 0)
GRIS = (120, 120, 120)
ROUGE = (220, 50, 50)
BLEU = (50, 100, 220)
VERT = (50, 180, 80)


# ==========================================================
# INITIALISATION DE LA FENÊTRE
# ==========================================================

def initialiser_fenetre(
        largeur=800,
        hauteur=600,
        titre="Simulation robot auto-équilibré"
):
    """
    Initialise la fenêtre Pygame.

    Paramètres
    ----------
    largeur : int
        Largeur de la fenêtre en pixels.

    hauteur : int
        Hauteur de la fenêtre en pixels.

    titre : str
        Titre de la fenêtre.

    Retour
    ------
    screen : pygame.Surface
        Surface principale de dessin.

    clock : pygame.time.Clock
        Horloge utilisée pour contrôler le FPS.
    """

    # Initialisation de Pygame
    pygame.init()

    # Création de la fenêtre
    screen = pygame.display.set_mode((largeur, hauteur))

    # Titre de la fenêtre
    pygame.display.set_caption(titre)

    # Horloge Pygame
    clock = pygame.time.Clock()

    return screen, clock


# ==========================================================
# CONVERSION MÈTRES -> PIXELS
# ==========================================================

def convertir_position(x_metre, origine_x, echelle):
    """
    Convertit une position physique (mètres)
    vers une position écran (pixels).

    Paramètres
    ----------
    x_metre : float
        Position physique en mètres.

    origine_x : int
        Origine écran en pixels.

    echelle : float
        Facteur de conversion mètre -> pixel.

    Retour
    ------
    int
        Position écran en pixels.
    """

    return int(origine_x + x_metre * echelle)


# ==========================================================
# DESSIN DU SOL
# ==========================================================

def dessiner_sol(screen):
    """
    Dessine le sol du simulateur.
    """

    # Taille de la fenêtre
    largeur, hauteur = screen.get_size()

    # Position verticale du sol
    y_sol = int(hauteur * 0.75) + 25

    # Ligne principale du sol
    pygame.draw.line(
        screen,
        NOIR,
        (0, y_sol), #début de ligne
        (largeur, y_sol), #fin de ligne
        3           #épaisseur
    )

    # Petits traits pour effet visuel
    for x in range(0, largeur, 40):

        pygame.draw.line(
            screen,
            NOIR,
            (x, y_sol),
            (x + 15, y_sol + 10),
            1
        )


# ==========================================================
# DESSIN DU ROBOT
# ==========================================================

def dessiner_robot(screen, x_w, theta, l, phi_roue=0.0):
    """
    Dessine le robot auto-équilibré.

    Paramètres
    ----------
    screen : pygame.Surface
        Fenêtre principale.

    x_w : float
        Position horizontale de la roue (m).

    theta : float
        Angle du pendule (rad).

    l : float
        Longueur entre l'axe des roues
        et le centre de masse (m).

    phi_roue : float
        Angle de rotation visuel de la roue (rad).
    """

    # Taille de la fenêtre
    largeur, hauteur = screen.get_size()

    # Facteur d'échelle :
    # conversion mètres -> pixels
    scale = 250 # 1 mètre = 250 pixels

    # Position de référence au centre écran
    x0 = largeur // 2

    # Position verticale du robot
    y0 = int(hauteur * 0.75)

    # ======================================================
    # POSITION DE LA ROUE
    # ======================================================

    x_roue = convertir_position(x_w, x0, scale)

    y_roue = y0

    # ======================================================
    # POSITION DU CENTRE DE MASSE
    # ======================================================

    x_p = x_roue + int(l * np.sin(theta) * scale)

    y_p = y_roue - int(l * np.cos(theta) * scale)

    # Rayon visuel de la roue
    rayon_roue = 25

    # ======================================================
    # DESSIN DU CORPS DU ROBOT
    # ======================================================

    pygame.draw.line(
        screen,
        NOIR,
        (x_roue, y_roue),
        (x_p, y_p),
        6
    )

    # ======================================================
    # DESSIN DE LA ROUE
    # ======================================================

    pygame.draw.circle(
        screen,       # surface où dessiner
        GRIS ,        # couleur
        (x_roue, y_roue), # centre du cercle
        rayon_roue,   # rayon en pixels
        4            # épaisseur
    )

    # ======================================================
    # CROIX VISUELLE DE LA ROUE
    # ======================================================

    longueur_croix = rayon_roue * 0.8

    dx = longueur_croix * np.cos(phi_roue)

    dy = longueur_croix * np.sin(phi_roue)

    # Première diagonale
    pygame.draw.line(
        screen,
        NOIR,
        (int(x_roue - dx), int(y_roue - dy)),
        (int(x_roue + dx), int(y_roue + dy)),
        2
    )

    # Deuxième diagonale
    pygame.draw.line(
        screen,
        NOIR,
        (int(x_roue + dy), int(y_roue - dx)),
        (int(x_roue - dy), int(y_roue + dx)),
        2
    )

    # ======================================================
    # AXE CENTRAL DE LA ROUE
    # ======================================================

    pygame.draw.circle(
        screen,
        NOIR,
        (x_roue, y_roue),
        5
    )

    # ======================================================
    # CENTRE DE MASSE
    # ======================================================

    pygame.draw.circle(
        screen,
        ROUGE,
        (x_p, y_p),
        8
    )


# ==========================================================
# AFFICHAGE DES INFORMATIONS
# ==========================================================

def afficher_infos(screen, temps, x_w, theta):
    """
    Affiche les informations de simulation.

    Paramètres
    ----------
    temps : float
        Temps courant de simulation.

    x_w : float
        Position horizontale.

    theta : float
        Angle du robot.
    """

    # Police d'écriture
    font = pygame.font.Font(None, 26)

    # Liste des textes à afficher
    infos = [

        f"Temps : {temps:.2f} s",

        f"Position x_w : {x_w:.3f} m",

        f"Angle theta : {np.rad2deg(theta):.2f} deg",

        "Mode : simulation physique sans regulation"
    ]

    # Affichage ligne par ligne
    for i, texte in enumerate(infos):

        rendu = font.render(
            texte,
            True,
            NOIR
        )

        screen.blit(
            rendu,
            (20, 20 + i * 28)
        )


# ==========================================================
# RAFRAÎCHISSEMENT COMPLET
# ==========================================================

def mettre_a_jour_affichage(
        screen,
        t,
        x_w,
        theta,
        l,
        phi_roue=0.0
):
    """
    Met à jour complètement l'affichage.

    Étapes :
        1) Effacer l'écran
        2) Dessiner le sol
        3) Dessiner le robot
        4) Afficher les informations
        5) Rafraîchir l'écran
    """

    # Effacement écran
    screen.fill(BLANC)

    # Dessin du sol
    dessiner_sol(screen)

    # Dessin du robot
    dessiner_robot(
        screen,
        x_w,
        theta,
        l,
        phi_roue
    )

    # Affichage des infos
    afficher_infos(
        screen,
        t,
        x_w,
        theta
    )

    # Mise à jour écran
    pygame.display.flip()