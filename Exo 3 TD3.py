import math

print("Calcul du diamètre d'un volet roulant\n")

d0 = float(input("Entrer le diamètre de l'axe en mm: "))
n = int(input("Entrer nombre de tours n: "))

epaisseur = 7.5 + 1.5  # épaisseur réelle enroulée = 9 mm

print("\nCalcul de la longueur L pour chaque tour:\n")

L_total = 0

for tour in range(1, n + 1):
    d = d0 + 2 * (tour - 1) * epaisseur
    c = math.pi * d
    L_total += c
    print(f"Tour {tour:2d} | Diamètre = {d:6.1f} mm | Longueur enroulée = {L_total:.0f} mm")

print(f"\nLongueur totale enroulée pour {n} tours : {L_total} mm")
