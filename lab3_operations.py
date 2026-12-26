a = 17
b = 4
print(f"{a} + {b} = {a + b}")
print(f"{a} - {b} = {a - b}")
print(f"{a} * {b} = {a * b}")
print(f"{a} / {b} = {a / b}")     # <i><em class="text-gray-900 editor-text-italic" style="white-space: pre-wrap;"># division classique → float</em></i>

print(f"{a} // {b} = {a // b}")   # <i><em class="text-gray-900 editor-text-italic" style="white-space: pre-wrap;"># quotient entier</em></i>
print(f"{a} % {b} = {a % b}")     # <i><em class="text-gray-900 editor-text-italic" style="white-space: pre-wrap;"># reste</em></i>
print(f"{a} ** {b} = {a ** b}")   # <i><em class="text-gray-900 editor-text-italic" style="white-space: pre-wrap;"># puissance (a^b)</em></i>

x = 20
y = 15

print(x == y)   #<i><em class="text-gray-900 editor-text-italic" style="white-space: pre-wrap;"># False</em></i>
print(x != y)   #<i><em class="text-gray-900 editor-text-italic" style="white-space: pre-wrap;"># True</em></i>
print(x < y)    #<i><em class="text-gray-900 editor-text-italic" style="white-space: pre-wrap;"># False</em></i>
print(x >= y)   #<i><em class="text-gray-900 editor-text-italic" style="white-space: pre-wrap;"># True</em></i>
print("NNNNNNNNN")
age = 22
permis = True
casier_vierge = False

peut_conduire = (age >= 18) and permis
print(peut_conduire)

peut_louer_voiture = (age >= 21) or (permis and casier_vierge)
print(peut_louer_voiture)

sanction = not casier_vierge
print(sanction)
#
#Mini-projet : calcul de réduction de prix
print("Mini-projet : calcul de réduction de prix")
try:
 prix_initial = float(input("Prix du produit (€) : "))
except ValueError:
    print("Saisie invalide pour le prix.")
    exit(1)
statut = input("Êtes-vous étudiant ? (o/n) ").strip().lower()
fidelite = input("Fidélité (en années) : ").strip()
try:
    fidelite = int(fidelite)
except ValueError:
    print("Saisie invalide pour la fidélité.")
    exit(1)
reduction = 0.0
if statut == "o":
    reduction += prix_initial * 0.10  # 10 %</em></i>
if fidelite >= 5:
    reduction += prix_initial * 0.15 # 15 %</em></i>
if prix_initial > 100:
    reduction += 5.0  # réduction fixe supplémentaire</em></i>
prix_final = prix_initial - reduction
if prix_final < 0:
    prix_final = 0.0  # garde-fou</em></i>
print(f"Réduction totale : {reduction:.2f} €")
print(f"Prix final : {prix_final:.2f} €")