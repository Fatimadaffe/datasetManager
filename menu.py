from gestion import *
from statistiques import *

def Menu():

    while True:

        print("\n===== MENU =====")
        print("1. Ajouter un dataset")
        print("2. Afficher les datasets")
        print("3. Rechercher")
        print("4. Trier")
        print("5. Modifier")
        print("6. Supprimer")
        print("7. Statistiques")
        print("8. Sauvegarder dans un fichier CSV")
        print("9. Charger et afficher le fichier CSV")
        print("10. Quitter")

        choix = input("Votre choix : ").strip()
        if choix == "1":
            Ajout()
        elif choix == "2":
            Affichage()
        elif choix == "3":
            Recherche()
        elif choix == "4":
            Trie()
        elif choix == "5":
            Modification()
        elif choix == "6":
            Suppression()
        elif choix == "7":
            Statistiques()
        elif choix == "8":
            Sauvegarde()
        elif choix == "9":
            Recharge()
        elif choix == "10":        
            Sortie()
        else:
            print("Choix invalide.")    
