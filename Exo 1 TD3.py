print("Calcul d'un prêt immobilier ou d'un crédit à la consommation.\n")

C = float(input("Entrer le montant du prêt ou crédit: "))
t = float(input("Entrer le taux annuel en %: "))
N = int(input("Entrer le nombre d'années : "))

i = t / 100 / 12          # taux mensuel
n = N * 12                # nombre total de mensualités

# Formule de la mensualité
M = C * (i / (1 - (1 + i) ** (-n)))

print(f"\nLa mensualité avec intérêts est de {M:.2f} euros")
print(f"Le taux mensuel est de {i:.4f}\n")

print("Tableau d'amortissement :\n")
print("Mois | Mensualité | Intérêts | Capital remboursé | Capital restant dû | Intérêts cumulés")

capital = C
interets_cumules = 0

for mois in range(1, n + 1):
    interets = capital * i
    capital_remb = M - interets
    capital -= capital_remb
    interets_cumules += interets

    print(f"{mois:4d} | {M:10.1f} | {interets:8.1f} | {capital_remb:17.1f} | {capital:17.1f} | {interets_cumules:15.2f}")
