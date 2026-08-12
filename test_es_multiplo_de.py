import unittest 
from math_utils import es_multiplo_de

class TestEsMultiploDe(unittest.TestCase):
    def test_4_es_multiplo_de_2(self):
        self.assertTrue(es_multiplo_de(4,2))

    def test_10_es_multiplo_de_3(self):
        self.assertFalse(es_multiplo_de(10,3))

    def test_3_es_multiplo_de_0(self):
        self.assertFalse(es_multiplo_de(3,0))

    def test_negativo_es_multiplo_de_positivo(self):
        self.assertTrue(es_multiplo_de(-10,5))
    

if __name__ == "___main__":
    unittest.main()