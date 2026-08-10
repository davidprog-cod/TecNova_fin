import unittest

from utils.validaciones import validar_correo


class TestValidarCorreo(unittest.TestCase):

    def test_correo_valido(self):
        resultado = validar_correo("usuario@gmail.com")

        self.assertTrue(resultado)

    def test_correo_invalido(self):
        resultado = validar_correo("usuario")

        self.assertFalse(resultado)


if __name__ == "__main__":
    unittest.main()