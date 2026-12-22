
from datetime import datetime
import json
from abc import ABC, abstractmethod


# 1. Mixin Horodatable
class Horodatable:

    def horodatage(self):
        date = datetime.now()
        print(f"[LOG] Action a {date}")


# 2. Mixin Validable
class Validable:

    def valider(self):

        if not getattr(self, "titre", None):
            raise ValueError("Titre manquant")

        print("Validation OK")


# 3. Mixin Serializable avec ABC
class SerializableMixin(ABC):

    @abstractmethod
    def to_dict(self):
        pass

    def to_json(self):
        return json.dumps(self.to_dict(), ensure_ascii=False)


# 4. Mixin Historisable
class Historisable:

    def __init__(self):
        self.historique = []

    def ajouter_historique(self, action):
        date = datetime.now()

        evenement = {
            "action": action,
            "date": str(date)
        }

        self.historique.append(evenement)

    def afficher_historique(self):

        for evenement in self.historique:
            print(evenement)


# 5. Classe principale Document
class Document(
    Horodatable,
    Validable,
    SerializableMixin,
    Historisable
):

    def __init__(self, titre, contenu):

        self.titre = titre
        self.contenu = contenu

        Historisable.__init__(self)

        self.ajouter_historique("Document cree")

    # Methode abstraite implementee
    def to_dict(self):

        return {
            "titre": self.titre,
            "contenu": self.contenu
        }

    # Methode de sauvegarde
    def sauvegarder(self):

        self.horodatage()
        self.valider()

        self.ajouter_historique("Document sauvegarde")

        print(f"Document '{self.titre}' sauvegarde.")


# 6. Programme principal
if __name__ == "__main__":

    # Creation du document
    doc = Document("Rapport", "Contenu important")

    # Sauvegarder
    doc.sauvegarder()

    # Afficher JSON
    print("\nDocument en JSON :")
    print(doc.to_json())

    # Afficher historique
    print("\nHistorique des actions :")
    doc.afficher_historique()
