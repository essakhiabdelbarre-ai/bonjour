entier = 42             # <i><em class="text-gray-900 editor-text-italic" style="white-space: pre-wrap;"># int</em></i>
flottant = 3.14        #  <i><em class="text-gray-900 editor-text-italic" style="white-space: pre-wrap;"># float</em></i>
texte = "Python"        # <i><em class="text-gray-900 editor-text-italic" style="white-space: pre-wrap;"># str</em></i>
vrai_ou_faux = True      #<i><em class="text-gray-900 editor-text-italic" style="white-space: pre-wrap;"># bool</em></i>

print(entier, "→", type(entier))
print(flottant, "→", type(flottant))
print(texte, "→", type(texte))
print(vrai_ou_faux, "→", type(vrai_ou_faux))

age_str = input("Quel âge as-tu ? ")
print("Tu as saisi :", age_str, "→", type(age_str))

age = int(age_str)
print("Après conversion :", age, "→", type(age))

try:
    age = int(input("Quel âge as-tu ? "))
    print(f"Dans 5 ans tu auras {age + 5} ans.")
except ValueError:
    print("Saisie invalide, merci d'entrer un entier.")


nombre = 10  #    <i><em class="text-gray-900 editor-text-italic" style="white-space: pre-wrap;"># nombre référence un int</em></i>
print(nombre)

nombre = 10 + 5 # <i><em class="text-gray-900 editor-text-italic" style="white-space: pre-wrap;"># le même nom nombre pointe désormais vers un autre int (15)</em></i>
print(nombre)

liste = [1, 2, 3]
liste.append(4)  #<i><em class="text-gray-900 editor-text-italic" style="white-space: pre-wrap;"># la référence reste la même, mais l'objet est modifié</em></i>

isinstance(nombre, int)