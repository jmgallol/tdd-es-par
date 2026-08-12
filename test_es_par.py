import unittest 
from math_utils import es_par

class TestEsPar(unittest.TestCase):
    def test_4_es_par(self):
        self.assertTrue(es_par(4))

    def test_10_par(self):
        self.assertTrue(es_par(10))

    def test_25_es_par(self):
        self.assertFalse(es_par(25))
        
    def test_negativo_es_par(self):
        self.assertTrue(es_par(-22))

        



if __name__ == "___main__":
    unittest.main()