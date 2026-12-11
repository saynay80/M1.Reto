# Proyecto: Gestor de inventario y ventas "La Esquina"

App de consola en Python 3.10+ (inventario, ventas, reportes). El objetivo es
refactorizar el código SIN cambiar su comportamiento.

## Comandos
- Pruebas: `pytest`
- Linter: `ruff check src`
- Ejecutar la app: `cd src; python main.py`

## Reglas (obligatorias)
- Después de CADA cambio corre `pytest` y `ruff check src`. No sigas si algo falla.
- Nunca modifiques `tests/` ni `pyproject.toml`.
- El comportamiento debe quedar idéntico: los 20 tests deben seguir pasando.
- Conserva estos nombres: `agregarProducto`, `buscarProducto`, `INVENTARIO`,
  `VENTAS`, `reiniciar_sistema`.
- Una refactorización a la vez, con cambios pequeños y revisables.
- Antes de editar, muestra el plan y espera mi aprobación.
- No toques nada fuera de `src/` sin preguntar.

## Estilo
- Código y comentarios en español.
- Nombres en snake_case, funciones cortas, `with open(...)` para archivos.
- Sin código muerto ni código comentado.