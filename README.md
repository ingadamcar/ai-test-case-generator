# AI Test Case Generator

Proyecto de portafolio QA: convierte una historia de usuario en casos de
prueba estructurados, los valida y genera pruebas PyTest a partir de ellos.

## El problema

Cuando un QA recibe una historia de usuario, diseña los casos a mano:
camino feliz, errores y casos borde. Es repetitivo y es fácil que se
escape un caso o que un caso quede incompleto.

## Cómo funciona

```
historia de usuario (texto)
        │
        ▼
generador.py        propone casos (positivo / negativo / borde)
        │
        ▼
validador.py        rechaza casos incompletos, tipos inválidos e ids repetidos
        │
        ▼
output/casos.json   casos válidos en JSON
        │
        ▼
generador_pytest.py convierte cada caso válido en una prueba PyTest
```

## Estado actual (honesto)

- El generador corre en **modo simulado, sin llave de IA**: lee los
  criterios de aceptación de la historia y los clasifica por palabras
  clave. La función `generar_casos(historia)` está diseñada para que,
  cuando haya una llave de OpenAI o Claude, solo se cambie su interior
  para pedirle los casos a la IA; el validador y el resto no se tocan.
- Las pruebas PyTest generadas verifican que cada caso esté completo y
  bien clasificado. Todavía no hay una app o API real conectada.

## Cómo correrlo

```bash
python main.py          # genera output/casos.json y tests/test_casos_generados.py
pip install pytest
pytest                  # corre las pruebas generadas
```

La historia de ejemplo está en `examples/historia_login.txt`. Para probar
con otra historia, edita ese archivo manteniendo los criterios de
aceptación como líneas que empiezan con `-`.

## Estructura

| Archivo | Para qué sirve |
|---|---|
| `main.py` | Orquesta el flujo completo |
| `generador.py` | Propone los casos desde la historia (modo simulado) |
| `validador.py` | Revisa que cada caso esté completo y bien clasificado |
| `generador_pytest.py` | Convierte casos válidos en pruebas PyTest |
| `examples/historia_login.txt` | Historia de usuario de ejemplo |
| `tests/test_casos_generados.py` | Pruebas generadas (salida del paso 4) |
| `output/casos.json` | Casos válidos generados |

## Historial de construcción

El proyecto se construyó paso a paso; cada commit es un paso:

1. Entrada y salida: historia en texto → casos de ejemplo en JSON.
2. Validador: ningún caso incompleto llega al resultado.
3. Generador en modo simulado sin llave.
4. Conversión de casos validados a pruebas PyTest.

## Siguientes pasos

- Conectar un proveedor de IA real detrás de `generar_casos()` usando
  una llave en variable de entorno (nunca en el repositorio).
- Apuntar las pruebas generadas contra una API pública de login.
- Reporte en Markdown con conteo por tipo de caso.
