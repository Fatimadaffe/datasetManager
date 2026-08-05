datasets = []

def Ajout():
    print("========== Ajout d'un dataset ========")

    nom=input("Nom du dataset : ")

    domaine= input("Domaine : ")

    while True:
         try:
             lignes = int(input("Nombre de lignes : "))
             break
         except ValueError:
             print("Veuillez saisir un nombre entier.")
    while True:
         try:
             colonnes = int(input("Nombre de colonnes : "))
             break
         except ValueError:
             print("Veuillez saisir un nombre entier.")

    while True:
         try:
             taille = float(input("Taille (Mo) : "))
             break
         except ValueError:
             print("Veuillez saisir un nombre entier.")       

    format_fichier=input("Format (CSV ou JSON) : ").lower()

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

def Affichage():
#elif choix == "2":
    print("Affichage...")
    for d in datasets:
        print(d)

def Recherche():
#elif choix == "3":
    if not datasets:
            print("Dataset non trouvé. Veuillez saisir un dataset existant.")
    else:
            print("Recherche...")
            recherche = input("Nom du dataset : ")
            trouve = False

    for d in datasets: 

        if d["nom"].lower() == recherche.lower():
                print(f'Dataset "{d["nom"]}" trouvé.')
                trouve = True
            #break

        #if trouve:
        #   break
        else:
                print("Dataset non trouvé. Veuillez saisir un dataset existant.")

            
def Trie():
#elif choix == "4":
        print("Trie .......")
        datasets.sort(key=lambda x: x["nom"])

        print("Liste des datasets triés :")

        for d in datasets:
            print("-", d["nom"])

def Modification():
#elif choix == "5":
        print("Modification .......")
        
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
    
def Suppression():
#elif choix == "6":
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

def Sauvegarde():
    if len(datasets) == 0:
        print("Aucun dataset à sauvegarder.")

    else:
        fichier = open("datasets.csv", "w", encoding="utf-8")

        fichier.write("Nom;Domaine;Lignes;Colonnes;Taille;Format;Public\n")

        for d in datasets:
            ligne = (
                f'{d["nom"]};'
                f'{d["domaine"]};'
                f'{d["lignes"]};'
                f'{d["colonnes"]};'
                f'{d["taille"]};'
                f'{d["format"]};'
                f'{d["public"]}\n'
            )

            fichier.write(ligne)

        fichier.close()

        print("Datasets sauvegardés avec succès.")

def Recharge():
     try:

        fichier = open("datasets.csv", "r", encoding="utf-8")

        contenu = fichier.readlines()

        if len(contenu) <= 1:
            raise ValueError

        print("\n===== Contenu du fichier =====")

        for ligne in contenu:
            print(ligne.strip())

        fichier.close()

     except FileNotFoundError:
         print("Le fichier datasets.csv n'existe pas.")

     except ValueError:
         print("Le fichier est vide.")


def Sortie():
#elif choix == "10":
        print("Au revoir.")
        exit()