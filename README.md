# Robot auto-équilibré

> **Projet en cours.** Le modèle du robot est établi et le simulateur est en construction. Le robot ne tient pas encore en équilibre, même en simulation.

Un robot auto-équilibré est un pendule inversé posé sur des roues : sans correction, il tombe. Ce projet commence par un simulateur en Python, pour comprendre la physique du robot et préparer sa commande.

Projet réalisé seul par Gaspari Mekogtso Labissinie.

![Schéma du pendule inversé sur roue](images/schema.png)

## État d'avancement

| Élément | État |
|---|---|
| Équations du robot (méthode de Lagrange, linéarisation, forme discrète) | Fait |
| Équations du moteur à courant continu | Fait |
| Simulation du moteur | Fait, testée |
| Affichage animé du robot | Fait, testé |
| Roue animée par le modèle du moteur | Fait, testé |
| Simulation de la chute du robot | Commencée |
| Liaison entre le moteur et le robot | À faire |
| Commande pour garder l'équilibre | À faire |

## Ce qui fonctionne

**Simulation du moteur.** À partir d'une tension, limitée à ±12 V, le programme calcule le courant, la vitesse, l'angle, le couple et la force transmise à la roue. À 6 V et à vide, le moteur se stabilise vers 18 rad/s et 1,9 A.

![Courant et vitesse du moteur à 6 V](images/moteur-6v.png)

**Affichage.** Une fenêtre Pygame montre la roue, le corps du robot, sa position et son angle. Dans l'image ci-dessous, le mouvement est imposé pour tester le dessin ; il ne vient pas encore de la physique.

![Fenêtre d'affichage du robot](images/affichage.png)

## Modèle physique

Le robot est décrit par quatre variables : la position et la vitesse de la roue, l'angle et la vitesse angulaire du corps. Les équations viennent de la méthode de Lagrange, puis sont linéarisées autour de la verticale et discrétisées par la méthode d'Euler.

Le détail des calculs est dans [equations.pdf](equations.pdf).

Paramètres actuels, regroupés dans `param.py` : base de 0,5 kg, corps de 0,3 kg, centre de masse à 12 cm de l'axe, roue de 5 cm de rayon.

Avec ces valeurs, le calcul confirme que le robot est instable sans commande : incliné de 5° au départ, il atteint l'horizontale en 0,44 s environ. Le modèle linéarisé est commandable, donc une commande peut en principe le stabiliser.

## Essayer

```
pip install -r requirements.txt
python test_moteur.py
python test_affichage.py
python test_affichage_moteur.py
```

- `test_moteur.py` trace les courbes du moteur à 6 V. Fermez chaque graphique pour voir le suivant.
- `test_affichage.py` montre le robot avec un mouvement imposé.
- `test_affichage_moteur.py` fait avancer la roue avec le modèle du moteur.

## Vérification

- Le modèle du moteur a été comparé à la solution exacte de ses équations : la vitesse concorde à moins de 0,001 rad/s sur 0,5 s.
- Les équations du robot ont été vérifiées séparément par un bilan d'énergie pendant la chute.
- Aucune mesure n'a encore été faite sur un robot réel.

## Prochaines étapes

1. Terminer la simulation de la chute du robot.
2. Relier la force du moteur au mouvement du robot.
3. Ajouter une commande qui garde le robot en équilibre.

## Technologies

Python, NumPy, Pygame, Matplotlib
