"""Paso 2: el validador.

Revisa que cada caso de prueba esté completo antes de aceptarlo,
igual que un QA senior revisando los casos de un junior.

Reglas:
- Debe tener id, titulo, tipo y resultado_esperado, ninguno vacío.
- El tipo solo puede ser: positivo, negativo o borde.
- No puede haber ids repetidos.
"""

TIPOS_VALIDOS = {"positivo", "negativo", "borde"}
CAMPOS_REQUERIDOS = ["id", "titulo", "tipo", "resultado_esperado"]


def validar_casos(casos: list[dict]) -> tuple[list[dict], list[str]]:
    """Devuelve (casos_validos, errores)."""
    validos = []
    errores = []
    ids_vistos = set()

    for caso in casos:
        id_caso = caso.get("id", "sin id")
        problemas = []

        for campo in CAMPOS_REQUERIDOS:
            if not str(caso.get(campo, "")).strip():
                problemas.append(f"falta el campo '{campo}'")

        if caso.get("tipo") not in TIPOS_VALIDOS:
            problemas.append(f"tipo inválido: '{caso.get('tipo')}'")

        if id_caso in ids_vistos:
            problemas.append(f"id repetido: '{id_caso}'")
        ids_vistos.add(id_caso)

        if problemas:
            errores.append(f"{id_caso}: " + "; ".join(problemas))
        else:
            validos.append(caso)

    return validos, errores
