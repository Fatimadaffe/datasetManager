from gestion import datasets

def Statistiques():

    domaines = {
    "Santé",
    "Finance",
    "Agriculture",
    "Transport",
    "Education"
    }


    nombre_datasets = len(datasets)
    if nombre_datasets == 0:
        print("Aucun dataset pour calculer des statistiques.")
    else:
        total_lignes = int (sum(d["lignes"] for d in datasets))
        moyenne_colonnes = sum(d["colonnes"] for d in datasets) / nombre_datasets if nombre_datasets > 0 else 0
        nombre_publics = len([d for d in datasets if d["public"]])
        nombre_prives = len([d for d in datasets if not d["public"]])
        nombre_csv = len([d for d in datasets if d["format"] == "csv"])
        nombre_json = len([d for d in datasets if d["format"] == "json"])
        repartition_domaines = {
            dom: len([d for d in datasets if d["domaine"] == dom])
            for dom in domaines 
        }
        print("==== Statistiques du catalogue ====")
        print(f"Nombre de datasets       : {nombre_datasets}")
        print(f"Nombre total de lignes   : {total_lignes}")
        print(f"Nombre moyen de colonnes : {round(moyenne_colonnes, 2)}")
        print(f"Datasets publics         : {nombre_publics}")
        print(f"Datasets privés          : {nombre_prives}")
        print(f"Format CSV               : {nombre_csv}")
        print(f"Format JSON             : {nombre_json}")
        print("Répartition par domaine :")
        for dom, nb in repartition_domaines.items():
            print(f"   - {dom} : {nb}")  
