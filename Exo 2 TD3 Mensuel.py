print("Calcul du capital acquis et des intérêts (intérêts calculés une fois par mois)\n")

C = float(input("Entrer le placement de départ: "))
v = float(input("Entrer le montant du versement mensuel: "))
t = float(input("Entrer le taux annuel en %: "))
N = int(input("Entrer le nombre d'années : "))

capital = C
taux_mensuel = t / 100 / 12
mois_total = N * 12

for mois in range(mois_total):
    capital += v
    capital *= (1 + taux_mensuel)

sans_interets = C + v * mois_total
interets = capital - sans_interets

print(f"\nLe capital acquis avec intérêts est de {capital:.2f} euros.")
print(f"Les intérêts gagnés sont de {interets:.2f} euros.")
print(f"Sans intérêts, le capital serait de {sans_interets:.2f} euros.")
