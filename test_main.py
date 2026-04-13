import pytest
from main import es_palindromo, es_primo, contar_vocales


# ─── Tests para es_palindromo ───────────────────────────────────────────────

class TestEsPalindromo:
    def test_palindromo_simple(self):
        assert es_palindromo("radar") is True

    def test_palindromo_reconocer(self):
        assert es_palindromo("reconocer") is True

    def test_no_palindromo(self):
        assert es_palindromo("hola") is False

    def test_palindromo_ignora_mayusculas(self):
        assert es_palindromo("Radar") is True

    def test_palindromo_ignora_espacios(self):
        assert es_palindromo("anita lava la tina") is True

    def test_palindromo_una_letra(self):
        assert es_palindromo("a") is True

    def test_palindromo_cadena_vacia(self):
        assert es_palindromo("") is True
        
    def test_palindromo_cadena_vacia(self):
        assert es_palindromo("roma") is True


# ─── Tests para es_primo ─────────────────────────────────────────────────────

class TestEsPrimo:
    def test_primo_dos(self):
        assert es_primo(2) is True

    def test_primo_siete(self):
        assert es_primo(7) is True

    def test_primo_trece(self):
        assert es_primo(13) is True

    def test_no_primo_uno(self):
        assert es_primo(1) is False

    def test_no_primo_cero(self):
        assert es_primo(0) is False

    def test_no_primo_negativo(self):
        assert es_primo(-5) is False

    def test_no_primo_compuesto(self):
        assert es_primo(25) is False

    def test_no_primo_par(self):
        assert es_primo(10) is False

    def test_primo_grande(self):
        assert es_primo(97) is True


# ─── Tests para contar_vocales ───────────────────────────────────────────────

class TestContarVocales:
    def test_solo_vocales(self):
        assert contar_vocales("aeiou") == 5

    def test_sin_vocales(self):
        assert contar_vocales("bcdfg") == 0

    def test_frase_normal(self):
        assert contar_vocales("hola mundo") == 4

    def test_ignora_mayusculas(self):
        assert contar_vocales("HOLA") == 2

    def test_cadena_vacia(self):
        assert contar_vocales("") == 0

    def test_numeros_y_simbolos(self):
        assert contar_vocales("123!@#") == 0

    def test_python_mola(self):
        assert contar_vocales("Python mola") == 4
