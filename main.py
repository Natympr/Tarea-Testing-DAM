def es_palindromo(texto: str) -> bool:
    """Verifica si una palabra o frase es un palíndromo (ignorando mayúsculas y espacios)."""
    texto_limpio = texto.replace(" ", "").lower()
    return texto_limpio == texto_limpio[::-1]


def es_primo(numero: int) -> bool:
    """Verifica si un número entero positivo es primo."""
    if numero < 2:
        return False
    if numero == 2:
        return True
    if numero % 2 == 0:
        return False
    for i in range(3, int(numero ** 0.5) + 1, 2):
        if numero % i == 0:
            return False
    return True


def contar_vocales(texto: str) -> int:
    """Cuenta el número de vocales (a, e, i, o, u) en un texto, ignorando mayúsculas."""
    vocales = "aeiouáéíóúü"
    return sum(1 for c in texto.lower() if c in vocales)


if __name__ == "__main__":
    print("=== Palíndromo ===")
    palabras = ["radar", "hola", "reconocer", "nada"]
    for p in palabras:
        print(f"  '{p}' → {es_palindromo(p)}")

    print("\n=== Números primos ===")
    numeros = [1, 2, 7, 10, 13, 25, 69]
    for n in numeros:
        print(f"  {n} → {es_primo(n)}")

    print("\n=== Contar vocales ===")
    textos = ["Hola Mundo", "Natalia", "aeiou"]
    for t in textos:
        print(f"  '{t}' → {contar_vocales(t)}")
