"""Paso 1: entrada y salida, sin IA todavía.

Lee una historia de usuario desde un archivo de texto y escribe
casos de prueba de ejemplo en formato JSON.

Más adelante, la lista CASOS_DE_EJEMPLO será reemplazada por la
respuesta de una IA. Por ahora es fija para entender el flujo:
historia escrita -> casos de prueba -> archivo JSON.
"""

import json
from pathlib import Path

from validador import validar_casos

# Cada caso de prueba es un diccionario con 4 datos:
# - id: identificador único
# - titulo: qué se prueba
# - tipo: positivo (camino feliz), negativo (error) o borde (límite)
# - resultado_esperado: qué debería pasar
CASOS_DE_EJEMPLO = [
    {
        "id": "TC-001",
        "titulo": "Inicio de sesión con correo y contraseña correctos",
        "tipo": "positivo",
        "resultado_esperado": "El sistema permite el acceso a la cuenta",
    },
    {
        "id": "TC-002",
        "titulo": "Inicio de sesión con contraseña incorrecta",
        "tipo": "negativo",
        "resultado_esperado": "El sistema muestra un error y no permite el acceso",
    },
    {
        "id": "TC-003",
        "titulo": "Inicio de sesión con campos vacíos",
        "tipo": "borde",
        "resultado_esperado": "El sistema pide completar los campos",
    },
]


def main() -> None:
    carpeta = Path(__file__).parent
    historia = (carpeta / "examples" / "historia_login.txt").read_text(encoding="utf-8")

    print("Historia de usuario leída:")
    print(historia)

    # Paso 2: antes de guardar, el validador revisa cada caso.
    # Solo los casos completos llegan al archivo final.
    validos, errores = validar_casos(CASOS_DE_EJEMPLO)
    for error in errores:
        print(f"Caso rechazado -> {error}")

    salida = carpeta / "output" / "casos.json"
    salida.parent.mkdir(exist_ok=True)
    salida.write_text(
        json.dumps(validos, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    print(f"Se generaron {len(validos)} casos válidos en: {salida}")


if __name__ == "__main__":
    main()
