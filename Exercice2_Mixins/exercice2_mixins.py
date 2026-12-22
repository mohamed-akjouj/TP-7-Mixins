
import json
import csv
from datetime import datetime


# 1. Mixin Serializable
class Serializable:

    def to_dict(self):
        return {
            "id": self.id,
            "description": self.description
        }

    def to_json(self):
        return json.dumps(self.to_dict(), ensure_ascii=False)

    @classmethod
    def from_json(cls, json_str):
        donnees = json.loads(json_str)
        return cls(**donnees)


# 2. Mixin Historisable
class Historisable:

    def __init__(self):
        self.historique = []

    def enregistrer_etat(self):
        ancien_etat = self.to_dict()

        self.historique.append({
            "date": datetime.now().isoformat(),
            "etat": ancien_etat
        })


# 3. Mixin Journalisable
class Journalisable:

    def journaliser(self, message):
        print(f"[Journal] {datetime.now()}: {message}")


# 4. Mixin Horodatable
class Horodatable:

    def horodatage(self):
        return datetime.now().isoformat()


# 5. Classe Contrat
class Contrat(
    Serializable,
    Historisable,
    Journalisable,
    Horodatable
):

    def __init__(self, id, description):

        if type(id) is not int or id <= 0:
            raise ValueError("ID invalide.")

        if not isinstance(description, str) or not description.strip():
            raise ValueError("Description invalide.")

        Historisable.__init__(self)

        self.id = id
        self.description = description

    # Modifier le contrat
    def modifier(self, nouvelle_desc):

        if not isinstance(nouvelle_desc, str) or not nouvelle_desc.strip():
            raise ValueError("Nouvelle description invalide.")

        self.journaliser(
            f"Modification du contrat {self.id}"
        )

        self.enregistrer_etat()

        self.description = nouvelle_desc

        print("Contrat modifie avec succes.")

    # Afficher l'historique
    def afficher_historique(self):

        for element in self.historique:
            print(element)


# 6. Export CSV
def exporter_csv(contrats, chemin):

    with open(chemin, "w", newline="", encoding="utf-8") as fichier:

        champs = ["id", "description"]

        writer = csv.DictWriter(
            fichier,
            fieldnames=champs,
            delimiter=";"
        )

        writer.writeheader()

        for contrat in contrats:
            writer.writerow(contrat.to_dict())


# 7. Programme principal
if __name__ == "__main__":

    # Creation du contrat
    c = Contrat(1, "Initial")

    # Modification
    c.modifier("Révisé")

    # Afficher JSON
    print("\nContrat en JSON :")
    print(c.to_json())

    # Reconstruire un contrat depuis JSON
    nouveau = Contrat.from_json(c.to_json())

    print("\nContrat reconstruit :")
    print(nouveau.to_json())

    # Afficher historique
    print("\nHistorique :")
    c.afficher_historique()

    # Horodatage
    print("\nDate actuelle :")
    print(c.horodatage())

    # Export CSV
    exporter_csv([c, nouveau], "contrats.csv")

    print("\nExport CSV termine.")
