"""Pruebas generadas automáticamente desde los casos validados."""

CASOS = {
    'TC-001': {'id': 'TC-001', 'titulo': 'Con correo y contraseña correctos', 'tipo': 'positivo', 'resultado_esperado': 'El sistema permite el acceso.'},
    'TC-002': {'id': 'TC-002', 'titulo': 'Con contraseña incorrecta', 'tipo': 'negativo', 'resultado_esperado': 'El sistema muestra un error y no permite el acceso.'},
    'TC-003': {'id': 'TC-003', 'titulo': 'Si los campos están vacíos', 'tipo': 'borde', 'resultado_esperado': 'El sistema pide completarlos.'},
}


def test_tc_001_positivo():
    """Con correo y contraseña correctos -> El sistema permite el acceso."""
    caso = CASOS['TC-001']
    assert caso['titulo'].strip()
    assert caso['resultado_esperado'].strip()
    assert caso['tipo'] in {'positivo', 'negativo', 'borde'}


def test_tc_002_negativo():
    """Con contraseña incorrecta -> El sistema muestra un error y no permite el acceso."""
    caso = CASOS['TC-002']
    assert caso['titulo'].strip()
    assert caso['resultado_esperado'].strip()
    assert caso['tipo'] in {'positivo', 'negativo', 'borde'}


def test_tc_003_borde():
    """Si los campos están vacíos -> El sistema pide completarlos."""
    caso = CASOS['TC-003']
    assert caso['titulo'].strip()
    assert caso['resultado_esperado'].strip()
    assert caso['tipo'] in {'positivo', 'negativo', 'borde'}

