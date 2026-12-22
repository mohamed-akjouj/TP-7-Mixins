
from datetime import datetime
import copy


# 1. Mixin de validation
class ValidationMixin:

    def valider(self):
        if not isinstance(self.titre, str) or not self.titre.strip():
            raise ValueError("Le titre de la tache est obligatoire.")

        print("Validation OK")


# 2. Mixin de gestion de l'historique
class HistoriqueMixin:

    def __init__(self):
        self.historique = []

    def enregistrer_historique(self):
        ancienne_description = copy.deepcopy(self.description)

        self.historique.append({
            "date": datetime.now(),
            "description": ancienne_description
        })

    def afficher_historique(self):
        if not self.historique:
            print("Aucun historique disponible.")
            return

        print("\n--- Historique de la tache ---")

        for i, version in enumerate(self.historique, start=1):
            print(f"Version {i}")
            print(f"Date : {version['date']}")
            print(f"Description : {version['description']}")
            print("------------------------")


# 3. Mixin de journalisation
class JournalisationMixin:

    def journaliser(self, message):
        date = datetime.now()
        print(f"[Journal] {date} : {message}")


# 4. Classe principale Tache
class Tache(
    ValidationMixin,
    HistoriqueMixin,
    JournalisationMixin
):

    def __init__(self, titre, description):

        self.titre = titre
        self.description = description
        self.date_creation = datetime.now()

        # Initialiser l'historique
        HistoriqueMixin.__init__(self)

        # Valider le titre
        self.valider()

        # Journaliser la creation
        self.journaliser(f"Creation de la tache : {self.titre}")

    # 5. Methode de mise a jour
    def mettre_a_jour(self, description):

        if not isinstance(description, str) or not description.strip():
            raise ValueError("La description ne peut pas etre vide.")

        # Enregistrer l'ancienne description
        self.enregistrer_historique()

        # Modifier la description
        self.description = description

        # Journaliser la modification
        self.journaliser(f"Modification de la tache : {self.titre}")

    # 6. Afficher les informations
    def afficher(self):

        print("\n--- Informations de la tache ---")
        print(f"Titre : {self.titre}")
        print(f"Description : {self.description}")
        print(f"Date de creation : {self.date_creation}")


# 7. Programme principal
if __name__ == "__main__":

    # Creation d'une tache
    tache = Tache(
        "Developpement Python",
        "Creer une application"
    )

    # Afficher la tache
    tache.afficher()

    # Premiere modification
    tache.mettre_a_jour("Ajouter une interface graphique")

    # Deuxieme modification
    tache.mettre_a_jour("Ajouter une base de donnees")

    # Afficher la tache apres modifications
    tache.afficher()

    # Consulter l'historique
    tache.afficher_historique()
