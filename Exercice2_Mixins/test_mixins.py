
import unittest
import os

from exercice2_mixins import Contrat, exporter_csv


class TestContrat(unittest.TestCase):

    # Test 1 : creation
    def test_creation(self):
        c = Contrat(1, "Initial")

        self.assertEqual(c.id, 1)
        self.assertEqual(c.description, "Initial")

    # Test 2 : modification
    def test_modifier(self):
        c = Contrat(1, "Initial")
        c.modifier("Révisé")

        self.assertEqual(c.description, "Révisé")

    # Test 3 : historique
    def test_historique(self):
        c = Contrat(1, "Initial")
        c.modifier("Révisé")

        self.assertEqual(len(c.historique), 1)
        self.assertEqual(
            c.historique[0]["etat"]["description"],
            "Initial"
        )

    # Test 4 : conversion JSON
    def test_to_json(self):
        c = Contrat(1, "Initial")

        texte = c.to_json()

        self.assertIn('"id": 1', texte)
        self.assertIn('"description": "Initial"', texte)
        self.assertNotIn("historique", texte)

    # Test 5 : chargement JSON
    def test_from_json(self):
        texte = '{"id": 1, "description": "Initial"}'

        c = Contrat.from_json(texte)

        self.assertEqual(c.id, 1)
        self.assertEqual(c.description, "Initial")

    # Test 6 : validation ID
    def test_id_invalide(self):
        with self.assertRaises(ValueError):
            Contrat(-1, "Initial")

    # Test 7 : validation description
    def test_description_invalide(self):
        with self.assertRaises(ValueError):
            Contrat(1, "")

    # Test 8 : modification invalide
    def test_modification_invalide(self):
        c = Contrat(1, "Initial")

        with self.assertRaises(ValueError):
            c.modifier("")

    # Test 9 : horodatage
    def test_horodatage(self):
        c = Contrat(1, "Initial")

        date = c.horodatage()

        self.assertIsInstance(date, str)
        self.assertIn("T", date)

    # Test 10 : export CSV
    def test_export_csv(self):
        c = Contrat(1, "Initial")

        exporter_csv([c], "test_contrats.csv")

        self.assertTrue(os.path.exists("test_contrats.csv"))

        os.remove("test_contrats.csv")


if __name__ == "__main__":
    unittest.main()
