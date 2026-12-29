"""Paso 4: convertir casos validados en pruebas PyTest.

Cada caso válido se convierte en una función test_...() dentro de
tests/test_casos_generados.py.

Ojo, con honestidad: todavía no hay una app de login conectada,
así que estas pruebas verifican que cada caso esté completo y
bien clasificado. Cuando se conecte una API o app real, el cuerpo
de cada prueba hará la petición y comparará el resultado real
contra resultado_esperado.
"""


def _nombre_funcion(caso: dict) -> str:
    # TC-001 -> test_tc_001_positivo
    return f"test_{caso['id'].lower().replace('-', '_')}_{caso['tipo']}"


def generar_archivo_pytest(casos: list[dict]) -> str:
    """Devuelve el código fuente del archivo de pruebas."""
    lineas = [
        '"""Pruebas generadas automáticamente desde los casos validados."""',
        "",
        "CASOS = {",
    ]
    for caso in casos:
        lineas.append(f"    {caso['id']!r}: {caso!r},")
    lineas += ["}", "", ""]

    for caso in casos:
        lineas += [
            f"def {_nombre_funcion(caso)}():",
            f'    """{caso["titulo"]} -> {caso["resultado_esperado"]}"""',
            f"    caso = CASOS[{caso['id']!r}]",
            "    assert caso['titulo'].strip()",
            "    assert caso['resultado_esperado'].strip()",
            "    assert caso['tipo'] in {'positivo', 'negativo', 'borde'}",
            "",
            "",
        ]

    return "\n".join(lineas)
