import unittest


def ejecutar_pruebas():
    loader = unittest.TestLoader()
    suite = loader.discover(start_dir=".", pattern="test_edades.py")
    runner = unittest.TextTestRunner(verbosity=2)
    resultado = runner.run(suite)
    return resultado.wasSuccessful()


if __name__ == "__main__":
    exito = ejecutar_pruebas()
    print(f"\nResultado de las pruebas: {'OK' if exito else 'FALLO'}")