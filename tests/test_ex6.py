import unittest
import pandas as pd
from exercises.ex6 import fun_total_goals


class TestExercise6(unittest.TestCase):

    def test_fun_total_goals_calculo_correcto(self):
        """Prueba que la función suma correctamente los goles locales y visitantes."""
        # Creamos un DataFrame simulado de prueba (Mock)
        datos_prueba = pd.DataFrame({
            'FTHG': [2, 1, 0, 3],  # Suma de goles locales = 6
            'FTAG': [1, 2, 1, 1]  # Suma de goles visitantes = 5
        })  # Total absoluto esperado = 11

        # Ejecutamos la función del Ejercicio 6
        goles_locales, goles_visitantes, total_absoluto = fun_total_goals(datos_prueba)

        # Comprobamos con aserciones que los cálculos sean exactamente los esperados
        self.assertEqual(goles_locales, 6, "Los goles locales no se han sumado correctamente")
        self.assertEqual(goles_visitantes, 5, "Los goles visitantes no se han sumado correctamente")
        self.assertEqual(total_absoluto, 11, "El total absoluto de goles es incorrecto")


if __name__ == '__main__':
    unittest.main()