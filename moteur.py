"""
moteur.py

Module de modélisation du moteur DC du robot auto-équilibré.

Ce module modélise :
    - la dynamique électrique du moteur,
    - le courant moteur,
    - le couple moteur,
    - la dynamique mécanique du rotor,
    - la conversion couple moteur -> force appliquée à la roue.
"""

import numpy as np


# ==========================================================
# SATURATION DE LA TENSION
# ==========================================================

def saturer_tension(V, params):
    """
    Limite la tension appliquée au moteur.

    Cela évite d'envoyer une tension supérieure à la tension disponible
    de la batterie ou du pont en H.

    Exemple :
        si V_max = 12 V,
        alors V reste entre -12 V et +12 V.
    """

    V_sat = np.clip(V, -params.V_max, params.V_max)

    return V_sat


# ==========================================================
# DYNAMIQUE ÉLECTRIQUE DU MOTEUR
# ==========================================================

def dynamique_electrique(V, omega_m, i, params):
    """
    Calcule la dérivée du courant moteur.

    Équation électrique du moteur DC :

        V = R i + L di/dt + Ke omega_m

    où :
        V        : tension appliquée au moteur
        R i      : chute de tension dans la résistance
        L di/dt  : chute de tension dans l'inductance
        Ke omega : force contre-électromotrice

    On isole di/dt :

        di/dt = (V - R i - Ke omega_m) / L
    """

    di_dt = (
        V
        - params.R_moteur * i
        - params.Ke * omega_m
    ) / params.L_moteur

    return di_dt


# ==========================================================
# CALCUL DU COUPLE MOTEUR
# ==========================================================

def calculer_couple_moteur(i, params):
    """
    Calcule le couple électromagnétique produit par le moteur.

    Équation :

        C_m = Kt i

    où :
        C_m : couple moteur
        Kt  : constante de couple
        i   : courant moteur
    """

    C_m = params.Kt * i

    return C_m


# ==========================================================
# DYNAMIQUE MÉCANIQUE DU MOTEUR
# ==========================================================

def dynamique_mecanique(C_m, C_r, omega_m, params):
    """
    Calcule l'accélération angulaire du moteur.

    Équation mécanique :

        J d(omega_m)/dt = C_m - C_r - f omega_m

    où :
        J omega_dot : terme inertiel du rotor
        C_m         : couple moteur produit
        C_r         : couple résistant externe
        f omega_m   : frottement visqueux interne

    On isole d(omega_m)/dt :

        d(omega_m)/dt = (C_m - C_r - f omega_m) / J
    """

    domega_dt = (
        C_m
        - C_r
        - params.f_moteur * omega_m
    ) / params.J_moteur

    return domega_dt


# ==========================================================
# INTÉGRATION EULER DU COURANT
# ==========================================================

def integrer_courant_euler(i, di_dt, Te):
    """
    Intègre le courant avec Euler directe.

        i[k+1] = i[k] + Te * di_dt
    """

    i_next = i + Te * di_dt

    return i_next


# ==========================================================
# INTÉGRATION EULER DE LA VITESSE MOTEUR
# ==========================================================

def integrer_vitesse_euler(omega_m, domega_dt, Te):
    """
    Intègre la vitesse angulaire du moteur.

        omega_m[k+1] = omega_m[k] + Te * domega_dt
    """

    omega_next = omega_m + Te * domega_dt

    return omega_next


# ==========================================================
# INTÉGRATION EULER DE L'ANGLE MOTEUR
# ==========================================================

def integrer_angle_euler(phi_m, omega_m, Te):
    """
    Intègre l'angle moteur.

        phi_m[k+1] = phi_m[k] + Te * omega_m[k]
    """

    phi_next = phi_m + Te * omega_m

    return phi_next


# ==========================================================
# CONVERSION COUPLE MOTEUR -> FORCE HORIZONTALE
# ==========================================================

def couple_vers_force(C_m, params):
    """
    Convertit le couple moteur en force horizontale sur la roue.

    Sans réducteur :

        F = C_m / R_roue

    Avec réducteur :

        C_roue = Ng * C_m

        F = C_roue / R_roue

    où :
        Ng      : rapport de réduction
        R_roue  : rayon de la roue
    """

    C_roue = params.Ng * C_m

    F = C_roue / params.R_roue

    return F


# ==========================================================
# FONCTION PRINCIPALE DU MOTEUR
# ==========================================================

def mettre_a_jour_moteur(V, i, omega_m, phi_m, Te, params, C_r=0.0):
    """
    Met à jour le modèle complet du moteur DC.

    Entrées :
        V       : tension appliquée au moteur
        i       : courant moteur actuel
        omega_m : vitesse angulaire actuelle du moteur
        phi_m   : angle moteur actuel
        Te      : période d'échantillonnage
        params  : fichier param.py
        C_r     : couple résistant externe

    Sorties :
        i_next       : courant moteur au pas suivant
        omega_next   : vitesse moteur au pas suivant
        phi_next     : position angulaire moteur au pas suivant
        C_m          : couple moteur
        F            : force horizontale appliquée à la roue
    """

    # 1) Saturation tension
    V = saturer_tension(V, params)

    # 2) Partie électrique
    di_dt = dynamique_electrique(
        V=V,
        omega_m=omega_m,
        i=i,
        params=params
    )

    i_next = integrer_courant_euler(
        i=i,
        di_dt=di_dt,
        Te=Te
    )

    # 3) Couple moteur
    C_m = calculer_couple_moteur(
        i=i_next,
        params=params
    )

    # 4) Partie mécanique
    domega_dt = dynamique_mecanique(
        C_m=C_m,
        C_r=C_r,
        omega_m=omega_m,
        params=params
    )

    omega_next = integrer_vitesse_euler(
        omega_m=omega_m,
        domega_dt=domega_dt,
        Te=Te
    )

    phi_next = integrer_angle_euler(
        phi_m=phi_m,
        omega_m=omega_next,
        Te=Te
    )

    # 5) Conversion couple -> force
    F = couple_vers_force(
        C_m=C_m,
        params=params
    )

    return i_next, omega_next, phi_next, C_m, F