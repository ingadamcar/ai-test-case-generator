"""Programa principal: historia -> casos generados -> validación -> JSON.

Flujo completo hasta el paso 4:
1. Lee la historia de usuario (examples/historia_login.txt).
2. El generador propone casos de prueba (modo simulado, sin llave).
3. El validador rechaza los casos incompletos.
4. Los casos válidos se guardan en output/casos.json y se
   convierten en pruebas PyTest en tests/test_casos_generados.py.
"""

import json
from pathlib import Path

from generador import generar_casos
from generador_pytest import generar_archivo_pytest
from validador import validar_casos


def main() -> None:
    carpeta = Path(__file__).parent
    historia = (carpeta / "examples" / "historia_login.txt").read_text(encoding="utf-8")

    print("Historia de usuario leída:")
    print(historia)

    casos = generar_casos(historia)
    print(f"El generador propuso {len(casos)} casos.")

    validos, errores = validar_casos(casos)
    for error in errores:
        print(f"Caso rechazado -> {error}")

    salida = carpeta / "output" / "casos.json"
    salida.parent.mkdir(exist_ok=True)
    salida.write_text(
        json.dumps(validos, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    print(f"Se guardaron {len(validos)} casos válidos en: {salida}")

    # Paso 4: los casos válidos se convierten en pruebas PyTest.
    archivo_tests = carpeta / "tests" / "test_casos_generados.py"
    archivo_tests.parent.mkdir(exist_ok=True)
    archivo_tests.write_text(generar_archivo_pytest(validos), encoding="utf-8")
    print(f"Se generaron {len(validos)} pruebas PyTest en: {archivo_tests}")


if __name__ == "__main__":
    main()
