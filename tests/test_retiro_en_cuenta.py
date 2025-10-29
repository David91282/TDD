import unittest
from src.cuenta import Cuenta

class TestRetiroEnCuenta(unittest.TestCase):
    def test_cuando_retiro_saldo_disminuye(self) -> None:
        cuenta = Cuenta()
        cuenta.ingresar(1000)
        cuenta.retirar(250)

        self.assertEqual(cuenta.saldo, 750)

    def test_retiro_mayor_que_saldo_levanta_excepcion(self) -> None:
        cuenta = Cuenta()
        cuenta.ingresar(100)

        with self.assertRaises(ValueError):
            cuenta.retirar(200)
    
    def test_retiro_cantidad_negativa_levanta_excepcion(self) -> None:
        cuenta = Cuenta()
        cuenta.ingresar(500)

        with self.assertRaises(ValueError):
            cuenta.retirar(-100)    

if __name__ == '__main__':
    unittest.main()
