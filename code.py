import os
import pandas as pd

# Chemin vers le fichier Excel
chemin_excel = 'C:/Account/User_name/Downloads/Creation_dossier/nom_du_fichier.xlsx'

# Préparation pour la lecture du fichier excel
df = pd.read_excel(chemin_excel, engine='openpyxl')

# Recupérer le repertoire de base
repertoire_base = os.path.dirname(chemin_excel)

# On va parcourir les lignes de la colonne
for dossier in df["libelle"]:
    nom_dossier = str(dossier).strip().replace(" ", "_")
    chemin_dossier = os.path.join(repertoire_base, nom_dossier)

    if not os.path.exists(chemin_dossier):
        os.makedirs(chemin_dossier)
        print(f"Dossier créé : {chemin_dossier}")
    else:
        print(f"Dossier déjà existant : {chemin_dossier}")

