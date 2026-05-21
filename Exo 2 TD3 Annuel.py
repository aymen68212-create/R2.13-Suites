print("Calcul du capital acquis et des intérêts (intérêts calculés une fois par an)\n")

C = float(input("Entrer le placement de départ: "))
v = float(input("Entrer le montant du versement mensuel: "))
t = float(input("Entrer le taux annuel en %: "))
N = int(input("Entrer le nombre d'années : "))

capital = C
taux = t / 100

for annee in range(N):
    capital += 12 * v
    capital *= (1 + taux)

sans_interets = C + 12 * v * N
interets = capital - sans_interets

print(f"\nLe capital acquis avec intérêts est de {capital:.2f} euros.")
print(f"Les intérêts gagnés sont de {interets:.2f} euros.")
print(f"Sans intérêts, le capital serait de {sans_interets:.2f} euros.")
