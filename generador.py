"""Paso 3: el generador de casos (modo simulado, sin llave).

Hoy NO usa una IA real. Lee los criterios de aceptación de la
historia (las líneas que empiezan con "-") y convierte cada uno
en un caso de prueba, clasificándolo por palabras clave.

La clave del diseño: la función generar_casos(historia) recibe
texto y devuelve una lista de casos. El día que haya llave de
OpenAI o Claude, solo se cambia el interior de esta función para
pedírselos a la IA; el resto del programa no se toca.
"""

PALABRAS_NEGATIVAS = ["incorrect", "error", "no permite", "rechaz", "inválid"]
PALABRAS_BORDE = ["vacío", "vacio", "límite", "limite", "máximo", "mínimo"]


def _clasificar(texto: str) -> str:
    texto = texto.lower()
    if any(palabra in texto for palabra in PALABRAS_BORDE):
        return "borde"
    if any(palabra in texto for palabra in PALABRAS_NEGATIVAS):
        return "negativo"
    return "positivo"


def generar_casos(historia: str) -> list[dict]:
    """Convierte los criterios de aceptación en casos de prueba."""
    casos = []
    numero = 1

    for linea in historia.splitlines():
        linea = linea.strip()
        if not linea.startswith("-"):
            continue

        criterio = linea.lstrip("- ").strip()
        # El criterio suele venir como "condición, resultado".
        # Separamos en la primera coma: antes = título, después = esperado.
        if "," in criterio:
            condicion, resultado = criterio.split(",", 1)
        else:
            condicion, resultado = criterio, criterio

        casos.append(
            {
                "id": f"TC-{numero:03d}",
                "titulo": condicion.strip().capitalize(),
                "tipo": _clasificar(criterio),
                "resultado_esperado": resultado.strip().capitalize(),
            }
        )
        numero += 1

    return casos
