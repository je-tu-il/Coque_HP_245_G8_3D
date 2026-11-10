# Spécifications Techniques & Rétro-Ingénierie — Coque 3D HP 245 G8

## 1. Contexte & Problématique Mécanique
Le PC portable **HP 245 G8** (plateforme commune TPN-I130 / TPN-I135, partagée avec HP 240 G8, 246 G8, HP 14s / 14-CF) présente un point de rupture structurel systématique au niveau des **charnières d'écran**.
Le couple de friction de l'écran en acier arrache les inserts métalliques surmoulés dans les fines colonnettes en plastique PC-ABS (1.2 mm d'épaisseur). Ce projet fournit une solution double :
1. **Un fond de panier de remplacement (Cover D)** renforcé (épaisseur 2.2 mm, bossages élargis pour inserts laiton M2.5).
2. **Un Bumper Exosquelette de renfort d'angle** qui coiffe l'angle arrière et dissipe le couple de torsion sur l'ensemble de la coque.

## 2. Spécifications Dimensionnelles (Châssis 14 pouces)
- **Dimensions hors-tout** : 324.0 mm (X) x 225.0 mm (Y) x 17.9 mm (Z).
- **Profondeur bac inférieur (Cover D)** : 10.5 mm.
- **Congés d'angle extérieurs** : Rayon R = 8.0 mm.
- **Ouvertures Flanc Droit** :
  - Alimentation DC barrel 4.5 mm (Y: 22-30 mm)
  - Port Ethernet RJ-45 escamotable (Y: 38-55 mm)
  - Sortie vidéo HDMI 1.4b (Y: 65-80 mm)
  - 2x Ports USB 3.0 Type-A (Y: 90-105 mm & 110-125 mm)
  - Prise Jack audio combo 3.5 mm (Y: 135-142 mm)
- **Ouvertures Flanc Gauche** :
  - Lecteur de carte SD pleine taille (Y: 45-70 mm)
  - Port USB 3.0 Type-C (Y: 80-91 mm)

## 3. Matériaux & Tolérances d'Impression FDM
- **PETG (Recommandé)** : Température buse 235°C, plateau 80°C. Retrait volumique +0.25%, jeu fonctionnel +0.35 mm. Température de transition vitreuse (Tg) : 80°C.
- **ABS / ASA (Alternative Industrielle)** : Température buse 250°C, plateau 100°C. Retrait +0.70%, jeu +0.60 mm. Tg : 105°C.
- **PLA Pro (Proscrit)** : Tg à 58°C provoquant le fluage thermique sous la zone du caloduc CPU AMD.

## 4. Inserts Filetés Laiton (M2.5)
- Perçage nominal : **Ø 3.6 mm** (profondeur 5.5 mm).
- Diamètre extérieur du bossage : **Ø 6.2 mm**.
- Insertion thermique : Fer à souder équipé d'une panne à insert réglé à 240°C.
