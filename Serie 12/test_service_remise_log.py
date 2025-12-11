import unittest
from service_remise_log import appliquer_remise


class TestAppliquerRemise(unittest.TestCase):

    def test_remise_valide(self):
        """Test avec une remise valide : 100 € avec 10 % → 90 €"""
        resultat = appliquer_remise(100, 0.10)
        self.assertAlmostEqual(resultat, 90)

    def test_remise_invalide_exception(self):
        """Test que l’on lève une ValueError si la remise est < 0 ou > 1"""
        with self.assertRaises(ValueError):
            appliquer_remise(100, -0.2)
        with self.assertRaises(ValueError):
            appliquer_remise(100, 1.5)


if __name__ == "__main__":
    unittest.main()
