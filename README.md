# Proyecto Python con Tests y GitHub Actions

## Funciones implementadas

| Función | Descripción |
|---|---|
| `es_palindromo(texto)` | Comprueba si una palabra/frase es palíndromo |
| `es_primo(numero)` | Comprueba si un número entero es primo |
| `contar_vocales(texto)` | Cuenta las vocales de un texto |

## Ejecutar en local

```bash
# Instalar pytest
pip install pytest

# Correr los tests
pytest test_main.py -v

# Ejecutar el programa principal
python main.py
```

## GitHub Actions

Cada vez que se hace un `push`, GitHub Actions ejecuta automáticamente todos los tests.  
Si los tests **pasan**  el código queda en el repositorio.  
Si los tests **fallan** la acción falla y se notifica al desarrollador.

El workflow se encuentra en `.github/workflows/tests.yml`.
