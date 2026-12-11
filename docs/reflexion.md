# Reflexión

Empecé repasando la Clase 4 desde antier. Aunque ya había entendido algo, no tenía todos los recursos para probar lo que veía al ritmo de la clase, y al practicarlo muchos puntos me quedaron mucho más claros. Al principio intenté seguir el ritmo de la clase y aprender de la documentación, pero después tuve que apoyarme en el chat web de Claude para completarla. El reto lo desarrollé hoy, con ese repaso como base.

El reto tuvo bastante más complejidad que el ritmo con el que veníamos llevando el curso: pasamos de ejemplos guiados a trabajar con código heredado real, con varios archivos, reglas de calidad y entrega con evidencia. Fue un buen desafío, pero el salto fue grande. Espero que en los siguientes retos el aumento de dificultad sea más gradual.

El código heredado me costó porque no es algo que yo hubiera escrito desde el inicio, y no tenía el contexto completo. Claude Code en la terminal local me ayudó a "domar a esa bestia": primero exploraba y proponía un plan en plan mode, y solo después editaba, con los tests y ruff como red de seguridad. En mi experiencia, además, no consumió tantos tokens como esperaba.

Lo que más me dio confianza para aceptar cambios fue combinar tres cosas: el plan, el diff y los números de pytest y ruff. En la refactorización de menu(), que los tests no cubren, me ayudó que comparara la salida de la app antes y después. En registrar_venta, la comparación de unos 4,600 casos me dio tranquilidad por tratarse de dinero.

Tuve que corregir o rechazar varias cosas: ofrecía hacer el commit por su cuenta, propuso tres commits donde yo quería uno, y su plan dijo que ruff quedaría sin errores cuando aún faltaban otras refactorizaciones. También me di cuenta de que mi regla de "no seguir si algo falla" en el CLAUDE.md era ambigua, porque ruff ya fallaba desde el inicio. La próxima vez la escribiría como "el número de errores de ruff no debe subir".

Aprendí que refactorizar con IA funciona mejor con cambios pequeños, un commit por cambio y verificación propia después de cada uno. Quiero aplicar este flujo con el código heredado en mi trabajo.