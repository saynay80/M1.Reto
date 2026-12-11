# Bitácora de refactorización

**Nombre:** Porfirio García Llamas
**Matrícula:** (completar)
**Fecha:** (completar)

Registro de cada refactorización realizada con Claude Code. En todas se trabajó
primero en plan mode (el plan se revisó antes de aprobar), las ediciones se
aprobaron manualmente y después de cada cambio se corrió `pytest` y
`ruff check src`.

**Punto de partida:** `pytest` = 20 passed · `ruff check src` = 20 errores.

**Preparación manual (sin prompt):** `ruff check src --fix` aplicó los 7 arreglos
seguros (líneas `# -*- coding`, un import sin usar, orden de imports y un modo
redundante en `open`). Resultado: 20 passed · ruff 20 → 13. Commit `211f5bc`.
No se cuenta como refactorización significativa.

| #  | Prompt usado | Cambio realizado | Justificación | Tests OK |
|----|--------------|------------------|---------------|----------|
| 1  | Revisa src/almacen.py. Las funciones de guardar y cargar abren el archivo con open() y luego lo cierran a mano. Quiero que lo cambies a with open(...) para que el archivo se cierre solo, aunque haya un error. Que todo siga funcionando igual: mismos nombres de funciones, mismos mensajes de error y mismos resultados. No toques tests/ ni pyproject.toml. Todavía no edites nada, primero dime tu plan. | En `src/almacen.py`, `guardar_datos` y `cargar_datos` ahora usan `with open(...)`. El `try/except` quedó solo alrededor de `json.load`, con los mismos mensajes y valores de retorno. | El archivo se cierra solo aunque ocurra un error en medio, sin llamadas manuales a `f.close()`. Elimina los dos avisos SIM115 de ruff. | 20 passed · ruff 13 → 11 · commit `2c8e9a4` |
| 2  | En src hay código que ya no se usa: reporteViejoCSV en reportes.py, calcular_descuento_viejo y un exportar_txt comentado en gestor.py. Antes de borrar nada, busca si algo los llama (código o tests) y dime qué encontraste. Si de verdad están muertos, quiero quitarlos. Que todo siga funcionando igual y sin tocar tests/ ni pyproject.toml. No edites todavía, primero dime tu plan. | Se eliminaron `reporteViejoCSV` (`reportes.py`), `calcular_descuento_viejo` y el bloque comentado `exportar_txt` (`gestor.py`): 28 líneas, solo eliminaciones. | La búsqueda en el código y en los tests no encontró ninguna referencia, así que estaban muertos. Menos código que mantener y desaparecen un N802 y un SIM115. | 20 passed · ruff 11 → 9 · commit `78d7510` |
| 3  | Cambia el nombre de hayArchivo a hay_archivo y de contadorVentas a contador_ventas en todo src. Antes revisa dónde se usan, incluidos los tests, y dime qué encontraste; si algún test usa alguno de esos nombres, no lo cambies y avísame. De paso simplifica el if/else de hay_archivo para que regrese el resultado directo. Mismo comportamiento y sin tocar tests/ ni pyproject.toml. No edites todavía, primero tu plan. | `hayArchivo` pasó a `hay_archivo` y `contadorVentas` a `contador_ventas` en `almacen.py`, `gestor.py` y `main.py`. `hay_archivo` ahora regresa `os.path.exists(ruta)` directamente. La clave `"contador"` del JSON no cambió. | Nombres en snake_case (PEP 8) y una función más simple. Ningún test usaba esos nombres. Mantener la clave del JSON conserva el formato de los archivos ya guardados. Elimina N802, N816 y SIM103. | 20 passed · ruff 9 → 6 · commit `ecaf5c1` |
| 4  | La función menu() de main.py es muy larga y compleja (ruff marca 17 de complejidad). Divídela en funciones pequeñas, una por opción, y que menu() solo decida cuál ejecutar. Mismo comportamiento y mismos textos en pantalla. No toques tests/ ni pyproject.toml. No edites todavía, primero tu plan. | `menu()` se dividió en `cargar_datos_iniciales`, `mostrar_opciones` y una función `opcion_...` por cada opción. Un diccionario `OPCIONES` despacha las opciones 1 a 7 y la 8 se trata aparte porque termina el ciclo. | Cada función tiene una sola responsabilidad y baja la complejidad de `menu()`. Como `pytest` no cubre `main.py`, Claude Code corrió la app antes y después con las mismas entradas (opciones 1 a 8, un precio inválido y una opción inválida) y la salida fue idéntica. | 20 passed · ruff 6 → 5 · commit `a799d1d` |
| 5  | registrar_venta en gestor.py tiene muchos if anidados (complejidad 12) y la lógica del descuento está repetida en cotizar. Saca el cálculo del descuento a una función aparte que usen las dos y aplana los if. Los resultados deben ser exactamente los mismos: descuentos, redondeos y mensajes de error. No toques tests/ ni pyproject.toml. No edites todavía, primero tu plan. | Se extrajeron `calcular_descuento_volumen` y `aplicar_descuento_vip`; `registrar_venta` y `cotizar` comparten el descuento por volumen. Las validaciones de `registrar_venta` pasaron a cláusulas de guarda en el mismo orden y con los mismos mensajes. | Menos anidación (de complejidad 12 a un valor aceptado por ruff) y se elimina la lógica duplicada del descuento. `cotizar` sigue sin aplicar el descuento VIP porque no recibe cliente. Se verificó con un script de comparación de unos 4,600 casos (umbrales, clientes VIP y errores) con salida idéntica. | 20 passed · ruff 5 → 0 · commit (completar hash) |

## Revisión de las sugerencias de Claude Code

- Tras la refactorización 1, ofreció hacer el commit y seguir con `reporteViejoCSV`. No se aceptó: el commit lo hice yo y ese código muerto se eliminó en la refactorización 2.
- En la refactorización 2, el plan decía que ruff quedaría "sin errores" después de cada paso, pero no era cierto: seguían los errores de las refactorizaciones siguientes. Claude Code lo aclaró en su resumen. También propuso revisar `MODO_DEBUG` y hacer tres commits; se dejó fuera y se usó un solo commit.
- En las refactorizaciones 3 a 5 volvió a ofrecer el commit. Todos los commits los hice yo después de verificar `pytest` y `ruff` por mi cuenta.
- La regla del `CLAUDE.md` de no continuar si algo falla se tuvo que interpretar, porque ruff ya fallaba desde el inicio. Claude Code la aplicó como "no agregar errores nuevos".

## Incidentes de configuración

(Completar solo con los que ocurrieron de verdad durante el reto. Ejemplo de formato:
síntoma, causa, solución y aprendizaje.)

## Reflexión final (10-15 líneas)

Ver `docs/reflexion.md`.
