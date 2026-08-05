#print("========== Ajout d'un dataset ========")

#nom=input("Nom du dataset : ")

#domaine= input("Domaine : ")

#lignes=int(input("Nombre de lignes : "))

#colonnes=int(input("Nombre de colonnes : "))

#taille=float(input("Taille (Mo) : "))

#format_fichier=input("Format (CSV ou JSON) : ").upper()

#public=input("Public (True/False) : ").strip().lower()=="true"

#Résumé ======================

#print("Résumé Dataset")

#print(f"Nom : {nom}")

#print(f"Domaine : {domaine}")

#print(f"Taille : {taille}")

#print(f"Lignes : {lignes}")

#print(f"Colonnes : {colonnes}")

#print(f"Format : {format_fichier}")

#print(f"Public : {'oui' if public else 'non'}")

#Dictionnaire de chaque dataset ===========

#dataset = {
 #   "nom": nom,
  #  "domaine": domaine,
  #  "lignes": lignes,
   # "colonnes": colonnes,
   # "taille": taille,
    #"format": format_fichier,
    #"public": public
#}
#print(dataset)

datasets = []
while True:

    print("\n===== MENU =====")
    print("1. Ajouter un dataset")
    print("2. Afficher les datasets")
    print("3. Rechercher")
    print("4. Quitter")

    choix = input("Votre choix : ")

    if choix == "1":
        print("========== Ajout d'un dataset ========")

        nom=input("Nom du dataset : ")

        domaine= input("Domaine : ")

        lignes=int(input("Nombre de lignes : "))

        colonnes=int(input("Nombre de colonnes : "))

        taille=float(input("Taille (Mo) : "))

        format_fichier=input("Format (CSV ou JSON) : ").upper()

        public=input("Public (True/False) : ").strip().lower()=="true"

        #Résumé ======================

        print("Résumé Dataset")

        print(f"Nom : {nom}")

        print(f"Domaine : {domaine}")

        print(f"Taille : {taille}")

        print(f"Lignes : {lignes}")

        print(f"Colonnes : {colonnes}")

        print(f"Format : {format_fichier}")

        print(f"Public : {'oui' if public else 'non'}")
        

        dataset = {
        "nom": nom,
        "domaine": domaine,
        "lignes": lignes,
        "colonnes": colonnes,
        "taille": taille,
        "format": format_fichier,
        "public": public
        }

        datasets.append(dataset)


        print(f'\nDataset "{dataset["nom"]}" ajouté avec succès.')

    elif choix == "2":
        print("Affichage...")
        for d in datasets:
            print(d)

    elif choix == "3":
        print("Recherche...")

       # while True:
        #     recherche = input("Nom du dataset : ")
         #    trouve = False

         #    for d in datasets:
          #       if d["nom"].lower() == recherche.lower():
          #           print(f'Dataset "{d["nom"]}" trouvé.')
           #          trouve = True
            #         break

             #if trouve:

        print(f"Domaine : {domaine}")

        print(f"Taille : {taille}")

        print(f"Lignes : {lignes}")
              #   break
             #else:
              #   print("Dataset non trouvé. Veuillez saisir un dataset existant.")

    elif choix == "4":
        print("Au revoir.")
        break
    else:
        print("Choix invalide.")


#     Domaines Autorisés ==============

domaines = {
    "Santé",
    "Finance",
    "Agriculture",
    "Transport",
    "Education"
}

if domaine in domaines:
    print("Domaine Valide")
else:
    print("Domaine Invalide")

#    Création de Listes ==============

datasets = []

datasets.append(dataset)

print(f'\nDataset "{dataset["nom"]}" ajouté avec succès.')

for d in datasets:
    print(d)

#      Recherche Dataset ============

while True:
    recherche = input("Nom du dataset : ")

    trouve = False

    for d in datasets:
        if d["nom"].lower() == recherche.lower():
            print(f'Dataset "{d["nom"]}" trouvé.')
            trouve = True
            break

    if trouve:
        break
    else:
        print("Dataset non trouvé. Veuillez saisir un dataset existant.")

#      Trie Dataset ==========

datasets.sort(key=lambda x: x["nom"])

print("Liste des datasets triés :")

for d in datasets:
    print("-", d["nom"])

while True:
    choix = input("Choisissez un dataset dans la liste : ")

    existe = False

    for d in datasets:
        if d["nom"].lower() == choix.lower():
            print(f'Dataset sélectionné : {d["nom"]}')
            existe = True
            break

    if existe:
        break
    else:
        print("Dataset inexistant. Veuillez choisir un dataset dans la liste.")

#        Modification Dataset ========

while True:
    nom_modif = input("Dataset à modifier : ")

    trouve = False

    for d in datasets:
        if d["nom"].lower() == nom_modif.lower():
            nouvelle_taille = float(input("Nouvelle taille : "))
            d["taille"] = nouvelle_taille

            print("Dataset modifié avec succès.")
            trouve = True
            break

    if trouve:
        break
    else:
        print("Dataset inexistant.")
        

#       Suppression Dataset ===========

while True:
    nom_sup = input("Nom du dataset à supprimer : ")

    trouve = False

    for d in datasets:
        if d["nom"].lower() == nom_sup.lower():
            datasets.remove(d)
            print(f'Dataset "{nom_sup}" supprimé.')
            trouve = True
            break

    if trouve:
        break
    else:
        print("Merci de choisir un dataset existant.")



print("\nListe finale des datasets :")

for d in datasets:
    print(d)