seuil = 10  
"""
try:
    note = float(input("Entrez la note de l'étudiant : "))
except ValueError:
    print("Saisie invalide.")
    exit(1)
if note < 0 or note > 20:
   print("ValueError")
   exit(1)
if note >= seuil:
    print("Admis")
else:
    print("Refusé")
"""
"""

mot_cle = "stop"
message = ""

while message.lower() != mot_cle:
    message = input("Tapez un message (ou 'stop' pour quitter) : ")
    if message.lower() != mot_cle:
        print(f"Vous avez saisi : {message}")

print("Boucle terminée, mot-clé détecté.")
"""
"""
#for i in range(0, 16,2): # va de 1 inclus à 6 exclu</em></i>
#    print(f"Nombre {i}")

fruits = ["pomme", "banane", "cerise"]

for index, fruit in enumerate(fruits):
    print(f"{index} → {fruit}")   

for index, fruit in enumerate(fruits, start=1):
    print(f"{index} → {fruit}")
"""
def saisir_notes():
 seuil = 10
 notes = []
 MaxNot = 7
 Comoteur = 0

 while  MaxNot > Comoteur :
     entree = input("Entrez une note ou 'stop' : ").strip()
     if entree.lower() == "stop":
         break
     try:
         note = float(entree)
         notes.append(note)
     except ValueError:
         print("Valeur incorrecte, merci d'entrer un nombre.")
         continue
     Comoteur+=1    
 else:
    print("رصيدكم غير كاف لاجراء هذه الملاكمة")

 for index, note in enumerate(notes, start=1):

     if note >= seuil :
         statut = "Admis"
     else:
      statut = "Refusé"
      print(f"Étudiant {index} : note {note} → {statut}") 
 if len(notes) > 0 :
    M = sum(notes)/len(notes)
    print(f"la moyane est {M}.")
      

saisir_notes()
