import unittest

from cuenta import depositar, retirar


class CuentaTest(unittest.TestCase):
    def test_depositar(self):
        self.assertEqual(depositar(100, 50), 150)

    def test_retirar(self):
        self.assertEqual(retirar(100, 30), 70)

    def test_saldo_insuficiente(self):
        with self.assertRaises(ValueError):
            retirar(10, 20)


if __name__ == "__main__":
    unittest.main()
