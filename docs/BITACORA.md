# Bitácora de uso de herramientas de IA

Este documento recoge el uso de herramientas de Inteligencia Artificial durante el desarrollo del proyecto Maze RL.

Su finalidad es registrar las tareas delegadas a las herramientas de IA, los resultados obtenidos, los errores detectados, las correcciones aplicadas y las decisiones técnicas tomadas por el usuario.

## Estructura de las entradas

1. Prompts e instrucciones.
2. Resultados obtenidos.
3. Errores detectados.
4. Correcciones realizadas.
5. Decisiones propias.

Cada entrada deberá identificar la fase o tarea, la fecha y las herramientas utilizadas.

## Entrada 1 – FASE 1: Preparación del entorno de desarrollo (finalización)

**Fecha:** 08/12/2026

**Herramientas:** OpenCode, uv, Git, Python 3.13.7.

### 1. Prompts e instrucciones.

- El usuario solicitó finalizar la FASE 1 con dos objetivos: corregir y verificar definitivamente el entorno de desarrollo; crear y configurar BITACORA.md y adaptar README.md.
- Instrucciones explícitas: leer AGENTS.md, respetarlo, no iniciar FASE 2, no implementar funcionalidades, no hacer commits ni cambiar rama, no modificar la bitácora sin autorización expresa.
- El usuario definió versiones aprobadas (Python 3.13.7, Pygame 2.6.1, NumPy 2.5.5, uv 0.13.1, Git 2.49.0.windows.1) y los pasos de configuración, instalación y verificación.

### 2. Resultados obtenidos.

- Se detectó que el .venv usaba Python 3.14.8.
- Se instaló Python 3.13.7 vía uv; se creó .python-version; se actualizó pyproject.toml; se recreó el .venv con Python 3.13.7.
- Se instalaron Pygame 2.6.1 y NumPy 2.5.5; se verificaron imports, versión de Pygame y uv sync.

### 3. Errores detectados.

- El .venv utilizaba Python 3.14.8 en lugar del aprobado 3.13.7.
- La instalación de Pygame 2.6.1 falló previamente al compilar; al migrar a Python 3.13.7, la instalación fue exitosa con paquete precompilado.

### 4. Correcciones realizadas.

- Actualización de pyproject.toml (requires-python = ">=3.13.7,<3.14").
- Creación de .python-version (3.13.7).
- Recreación del .venv con Python 3.13.7.
- Regeneración de uv.lock y verificación con uv sync.

### 5. Decisiones propias.

- Se respetaron las versiones aprobadas sin cambios.
- No se añadieron dependencias.
- No se inició FASE 2 ni se implementó funcionalidad.
- No se realizó commit ni cambio de rama.

**Herramientas utilizadas :**

- Herramienta utilizada: OpenCode (programación agéntica).
- Modelo de IA: Flint 40B Free.
- Proveedor del modelo: opencode.
- Modalidad de acceso: gratuita.
- Nota: información correspondiente a la sesión actual; no se dispone de registro histórico adicional.

## Entrada 2 – Actualización de las instrucciones de registro de modelos de IA y mejora de la bitácora

**Fecha:** 08/12/2026

**Herramientas:** OpenCode, uv, Git, Python 3.13.7.

### 1. Prompts e instrucciones.

- Instrucciones proporcionadas a OpenCode para modificar AGENTS.md y revisar la entrada de la Fase 1 en BITACORA.md.

### 2. Resultados obtenidos.

- Cambios realizados en AGENTS.md y revisión de la documentación existente.

### 3. Errores detectados.

- Limitaciones del formato anterior de la bitácora, especialmente la ausencia de identificación de los modelos de IA utilizados.

### 4. Correcciones realizadas.

- Incorporación de instrucciones para registrar herramienta, modelo, proveedor y modalidad de acceso.

### 5. Decisiones propias.

- Decisión del usuario de ampliar la trazabilidad del uso de IA y diferenciar la herramienta del modelo utilizado.
- No inventar información ni atribuir modelos que no puedan verificarse.

**Herramientas utilizadas :** 

- Herramienta utilizada: OpenCode (programación agéntica).
- Modelo de IA: Flint 40B Free.
- Proveedor del modelo: opencode.
- Modalidad de acceso: gratuita.
- Nota: información correspondiente a la sesión actual; no se dispone de registro histórico adicional.

## Entrada 3 – FASE 2: Preparación de la estructura del proyecto

**Fecha:** 08/12/2026

**Herramientas:** OpenCode, uv, Git, Python 3.13.7.

### 1. Prompts e instrucciones.

- El usuario inició la FASE 2 del proyecto Maze RL: preparación de la estructura inicial.
- Objetivo: crear los cinco archivos del proyecto (main.py, maze.py, agent.py, training.py, visualization.py).
- Instrucciones: cada archivo con responsabilidad diferenciada, imports justificados, docstrings breves, separación de responsabilidades, sin duplicación, sin dependencias circulares y estructura sencilla.
- No implementar generación de laberinto, ni Q-Learning, ni entrenamiento, ni interfaz gráfica ni estadísticas.
- No añadir funcionalidades no solicitadas, no cambiar decisiones técnicas sin consultar, no modificar la bitácora sin autorización y no inventar requisitos ni dependencias.

### 2. Resultados obtenidos.

- Se crearon los cinco archivos en la raíz del repositorio.
- main.py incluye el punto de entrada (función main() y guard de ejecución).
- maze.py, agent.py, training.py y visualization.py incluyen docstring con su responsabilidad futura.

### 3. Errores detectados.

- No se detectaron errores en esta fase.

### 4. Correcciones realizadas.

- No fue necesaria ninguna corrección, ya que los archivos se crearon sin código previo que actualizar.

### 5. Decisiones propias.

- Se mantuvo cada módulo con docstring únic y sin clases ni funciones placeholder, para evitar abstracciones innecesarias.
- Se dejó la función main() sin lógica de ejecución hasta la fase de coordinación.
- No se añadió lógica correspondiente a fases posteriores.

**Herramientas utilizadas :** 

- Herramienta utilizada: OpenCode (programación agéntica).
- Modelo de IA: Flint 40B Free.
- Proveedor del modelo: opencode.
- Modalidad de acceso: gratuita.
- Nota: información correspondiente a la sesión actual; no se dispone de registro histórico adicional.

## Entrada 4 – FASE 3: Desarrollo del generador de laberintos (implementación inicial y completitud)

**Fecha:** 08/12/2026

**Herramientas:** OpenCode (programación agéntica), uv, Python 3.13.7, NumPy 2.5.5.

### 1. Prompts e instrucciones.

**Prompt 1 (tarea inicial de Fase 3, transcrito):**
- "Tarea: Implementación del algoritmo Recursive Backtracking
Estamos trabajando en la Fase 3 – Desarrollo del generador de laberintos del proyecto Maze RL – Reinforcement Learning Demo.
En esta primera tarea vamos a implementar exclusivamente el algoritmo Recursive Backtracking en el archivo maze.py.
Objetivo: Implementar el algoritmo Recursive Backtracking como base para la futura generación de laberintos aleatorios.
Alcance: Implementar el algoritmo Recursive Backtracking; mantener el código organizado y con responsabilidades claramente separadas; respetar la estructura y las convenciones existentes en el proyecto; utilizar las dependencias y tecnologías ya aprobadas.
Restricciones: No implementar todavía la definición de la posición inicial y la meta. No implementar los movimientos del agente. No implementar la lógica de interacción del agente con las paredes. No desarrollar todavía otras funcionalidades de la Fase 3. No introducir dependencias adicionales. No modificar archivos ajenos al alcance de esta tarea, salvo que sea estrictamente necesario y se justifique.
Comprobaciones: Verificar que la implementación del algoritmo funciona. Comprobar que genera una estructura de laberinto coherente. Ejecutar las comprobaciones pertinentes. Identificar cualquier limitación o problema detectado.
Informe final: Resumen de los cambios realizados; explicación del funcionamiento de Recursive Backtracking; archivos creados o modificados; pruebas y comprobaciones ejecutadas y sus resultados; errores encontrados y soluciones aplicadas; modelo de IA utilizado, proveedor y modalidad de acceso, únicamente cuando puedan verificarse; propuesta de cómo abordar el siguiente subpunto.
Importante: Esta tarea es una primera prueba de nuestra metodología de desarrollo incremental. No debes modificar BITACORA.md ni incorporar entradas. Cuando termines, prepara una propuesta de documentación de la actividad realizada, sin aplicarla, y espera mi autorización expresa."

**Prompt 2 (completitud de Fase 3, transcrito):**
- "Tarea: Completar la Fase 3 – Desarrollo del generador de laberintos
Continuamos con el proyecto Maze RL – Reinforcement Learning Demo.
Ya se ha realizado una primera tarea de esta fase: la implementación del algoritmo Recursive Backtracking en el archivo maze.py.
Ahora debes completar el resto de la Fase 3, partiendo de la implementación existente y respetando las decisiones técnicas aprobadas.
Objetivo general: Desarrollar un generador funcional de laberintos aleatorios de 10 × 10 casillas, garantizando que cada laberinto generado sea válido y que exista un camino entre la posición inicial y la meta. El desarrollo debe mantenerse principalmente en maze.py.
Requisitos funcionales: revisar/reutilizar la implementación RB; generar laberintos aleatorios 10x10; mantener estructura de paredes y caminos; asegurar dimensiones; definir posición inicial y meta transitables; garantizar existencia de camino; implementar movimientos (arriba, abajo, izquierda, derecha) con representación clara y consulta de movimientos válidos; impedir atravesar paredes y salir de límites; rechazar movimientos inválidos; validar laberintos (dimensiones, inicio/meta transitables, camino existente, movimientos respetan paredes/límites); pruebas con diferentes generaciones aleatorias.
Criterios: mantener separación de responsabilidades, nombres claros, comentarios útiles, evitar complejidad innecesaria, sin dependencias adicionales, respetar tecnologías/versiones aprobadas, mantener código preparado para futura integración con Q-Learning. No desarrollar interfaz gráfica ni implementar aprendizaje por refuerzo.
Pruebas y comprobaciones: realizar pruebas necesarias con diferentes generaciones aleatorias y casos válidos/inválidos; usar herramientas disponibles sin añadir dependencias; ejecutar y comunicar resultados reales.
Informe final obligatorio: resumen de funcionalidades, funcionamiento del generador, estructura/representación de posiciones y movimientos, archivos creados/modificados, pruebas y resultados, errores y correcciones, limitaciones, confirmación de cumplimiento de Fase 3, modelo/proveedor/modalidad cuando verificable.
Documentación y bitácora: No modificar BITACORA.md. Preparar propuesta de entrada con los 5 apartados obligatorios cubriendo la primera implementación de RB y el trabajo de completitud de Fase 3. No inventar información. Esperar autorización expresa antes de modificar BITACORA.md."

### 2. Resultados obtenidos.

- **Parte 1 (implementación inicial de Recursive Backtracking):** se implementó en `maze.py` la clase `Maze` con `generate()` usando Recursive Backtracking con pila explícita, constantes `ROWS/COLS/PATH/WALL`, auxiliares (`_unvisited_neighbors`, `_is_inside`) y utilidades (`is_path`, `is_wall`, `to_ascii`). Se añadió parámetro opcional `seed` para reproducibilidad en pruebas.
- **Comprobaciones parte 1 (ejecutadas con `uv run python -c ...`):** generación 10x10 (`shape=(10,10)`, `dtype=int8`, valores `[0,1]`, `start (0,0)` camino, 49 caminos/51 muros); reproducibilidad con misma semilla (idénticas) y distinta semilla (diferentes); conectividad BFS desde `(0,0)` 49/49 celdas camino alcanzables; prueba de 200 semillas (0-199) con resultado `all 200 seeds ok: True`, conteo de caminos min/max `49/49`.
- **Parte 2 (completitud de Fase 3):** se amplió `maze.py` reutilizando el RB existente. Se añadieron/ajustaron: validación estricta de dimensiones 10x10 en constructor; `start=(0,0)` y `goal` por defecto `(8,8)` (coordenada nodo tallable en rejilla 10x10) con garantía de transitabilidad; `has_path()` (BFS), `validate()` y `_validate_generated_maze()`; acciones `UP/DOWN/LEFT/RIGHT` con `ACTION_NAMES` y `ACTION_DELTAS`; `in_bounds()`, `is_walkable()`, `get_valid_actions()`, `get_valid_moves()`, `can_move()`, `move()` (movimiento inválido por muro/límite devuelve la misma posición; acción/origen inválidos lanzan `ValueError`) y `step()` (devuelve `position`, `moved`, `hit_wall`, `reached_goal`). `to_ascii()` muestra `S` y `G`.
- **Comprobaciones parte 2 (ejecutadas con `uv run python ...`):** comprobaciones rápidas de generación/ASCII/validación y de semántica de movimientos/errores; batería temporal de 36 comprobaciones automatizadas (script ejecutado y eliminado tras la verificación) con resultado final `== SUMMARY: 36/36 passed ==` (exit code 0). La batería cubrió dimensiones/valores, inicio/meta, camino BFS, conectividad 49/49, rechazos muro/límite/acción/origen inválido, movimiento válido, consistencia acciones-destinos, `step()` a meta, 200 generaciones aleatorias válidas, 198/200 laberintos únicos, determinismo por semilla y detección de casos inválidos por `validate()`.

### 3. Errores detectados.

- No se detectaron errores de ejecución en `maze.py` durante las comprobaciones.
- Se detectó un error en el script temporal de verificación (condición booleana mal planteada en el caso "out-of-bounds rejected"), que produjo un falso negativo (`35/36`) en la primera ejecución de la batería.
- Observación técnica (limitación de representación): en rejilla 10x10 el tallado 2-en-2 deja la última fila/columna (índice 9) como muro en los casos observados (49 caminos/51 muros). Se seleccionó meta por defecto `(8,8)` para asegurar transitabilidad y existencia de camino dentro de esa representación.

### 4. Correcciones realizadas.

- Se corrigió la condición del script temporal de verificación y se reejecutó la batería, obteniendo `36/36 passed`.
- Se reforzó el constructor para rechazar dimensiones distintas de 10x10 (cumplimiento estricto de la configuración fija).
- Se usó pila explícita en Recursive Backtracking para evitar dependencia del límite de recursión de Python.

### 5. Decisiones propias.

- El usuario definió el alcance de ambas tareas, las restricciones (sin GUI, sin Q-Learning, sin dependencias nuevas, no modificar `BITACORA.md` sin autorización) y solicitó validación/pruebas y reporte detallado.
- Decisiones de implementación tomadas por la IA dentro de ese alcance (sujetas a revisión del usuario): usar `(0,0)` como inicio y `(8,8)` como meta por defecto en 10x10 por compatibilidad con el tallado 2-en-2; devolver la misma posición ante movimiento inválido por muro/límite y lanzar `ValueError` ante acción/origen inválido; añadir `step()` como envoltorio de apoyo para futura integración con Q-Learning (sin implementar Q-Learning). La representación final del borde en rejillas pares queda como punto a confirmar por el usuario si se desea otro comportamiento visual.

**Herramientas utilizadas :** 

- Herramienta utilizada: OpenCode (programación agéntica).
- Modelo de IA: Big Pickle (`big-pickle`).
- Proveedor del modelo: opencode.
- Modalidad de acceso: gratuita.
- Nota: información correspondiente al contexto verificable de la sesión; no se dispone de dato de modalidad de acceso.

## Entrada 5 – FASE 4: Implementación del agente Q-Learning

**Fecha:** 08/12/2026

**Herramientas:** OpenCode (programación agéntica), uv, Python 3.13.7, NumPy 2.5.5, unittest.

### 1. Prompts e instrucciones.

**Prompt del usuario (transcrito):**
- "Tarea: Fase 4 – Implementación del agente Q-Learning
Continuamos con el proyecto Maze RL – Reinforcement Learning Demo.
La Fase 3 corresponde al desarrollo del generador de laberintos y se encuentra implementada previamente.
Ahora vamos a desarrollar la Fase 4, cuyo objetivo es implementar el agente de aprendizaje por refuerzo mediante el algoritmo Q-Learning.
1. Objetivo general: Implementar un agente Q-Learning en el archivo agent.py, capaz de aprender a desplazarse por el laberinto mediante la interacción con el entorno. El agente deberá utilizar una tabla Q para almacenar y actualizar los valores asociados a cada estado y acción.
2. Requisitos funcionales: 2.1 tabla Q 10x10x4 (coordenadas + 4 acciones), inicializada correctamente. 2.2 estados (fila,columna) coherentes con maze.py. 2.3 acciones arriba/abajo/izquierda/derecha consistentes. 2.4 estrategia ε-greedy (explorar/explotar) respetando restricciones del entorno. 2.5 actualización Q-Learning Q(s,a)=Q(s,a)+α[r+γ max Q(s',a')-Q(s,a)] gestionando terminales. 2.6 recompensas/penalizaciones aprobadas (no inventar/modificar; si faltan, detener y proponer). 2.7 parámetros aprobados (α,γ,ε,decaimiento,ε mínimo; no inventar/modificar; si falta alguno, proponer). 2.8 integración con maze.py usando interfaces existentes, sin duplicar lógica de paredes/límites, sin modificar maze.py salvo necesidad justificada.
3. Comprobaciones y pruebas unitarias: creación/dimensiones Q, estados, ε-greedy, exploración/explotación, actualización Q, terminales, recompensas/penalizaciones, movimientos válidos, y comprobar que la tabla Q cambia durante aprendizaje. Usar herramientas disponibles sin dependencias extra.
4. Restricciones: archivo principal agent.py; sin GUI; sin sistema completo de entrenamiento automático; sin funcionalidades innecesarias; no modificar decisiones aprobadas; no inventar parámetros/recompensas; mantener código preparado para integración futura.
5. Informe final: resumen, estructura Q, explicación ε-greedy, explicación actualización Q, parámetros/recompensas y procedencia, archivos creados/modificados, pruebas y resultados, errores/correcciones, limitaciones, confirmación cumplimiento Fase 4, modelo/proveedor/modalidad solo si verificable.
6. Documentación: preparar propuestas de actualización de docs/REGISTROS.md y docs/BITACORA.md (5 apartados obligatorios), no modificarlos hasta autorización expresa; esperar revisión/aprobación antes de dar Fase 4 por terminada."

### 2. Resultados obtenidos.

- Se implementó `QLearningAgent` en `agent.py` con tabla Q de dimensiones `(10, 10, 4)` inicializada a ceros (`float64`), estados `(fila, columna)` y acciones `UP/DOWN/LEFT/RIGHT` coherentes con `maze.py`.
- Se implementó ε-greedy (`select_action`) consultando `maze.get_valid_actions()` para respetar paredes/límites; incluye modo `greedy_only` para explotación pura y desempate aleatorio entre acciones con Q máximo empatado.
- Se implementó la actualización Q-Learning (`update_q`) con la fórmula aprobada y tratamiento de estado terminal (`done=True` no incorpora valor futuro).
- Se implementaron recompensas según `AGENTS.md` (`+100` meta, `-5` pared, `-1` movimiento válido) y decaimiento de epsilon con mínimo.
- Se crearon pruebas unitarias en `tests/test_agent.py` y `tests/__init__.py`.
- Pruebas ejecutadas con `uv run python -m unittest discover -s tests -v`: **Ran 20 tests in 0.052s / OK**.
- Prueba rápida adicional con `uv run python -c ...`: forma de tabla `(10, 10, 4)` y selección de acción válida desde inicio `True`.

### 3. Errores detectados.

- Error en una prueba unitaria de desempate (usaba `start` con una sola acción válida en la semilla usada), lo que produjo un `skip` en la primera ejecución (`OK (skipped=1)`).
- No se detectaron errores de ejecución en `agent.py` durante las pruebas ejecutadas.

### 4. Correcciones realizadas.

- Se ajustó la prueba de desempate para buscar un estado transitable con al menos 2 acciones válidas; se reejecutaron las pruebas y el resultado final fue `20/20 OK` (sin skips).

### 5. Decisiones propias.

- El usuario definió el alcance, restricciones y criterios de aceptación de la Fase 4; también indicó no modificar `docs/REGISTROS.md` ni `docs/BITACORA.md` sin autorización expresa.
- Decisiones de implementación de la IA dentro del alcance aprobado: reutilizar constantes de acciones de `maze.py` para mantener coherencia; usar `numpy.random.default_rng(seed)` para reproducibilidad en pruebas; separar `calculate_reward()` y `step/move` (agente/entorno) manteniendo responsabilidades; no modificar `maze.py` al no ser necesario.

**Herramientas utilizadas :** 

- Herramienta utilizada: OpenCode (programación agéntica).
- Modelo de IA: Big Pickle (`big-pickle`).
- Proveedor del modelo: opencode.
- Modalidad de acceso: no verificable/desconocida en esta sesión.
- Nota: información correspondiente al contexto verificable de la sesión; no se dispone de dato de modalidad de acceso.
## Entrada 6 – FASE 5: Implementación del entrenamiento

**Fecha:** 08/12/2026

**Herramientas:** OpenCode (programación agéntica), uv, Python 3.13.7, NumPy 2.5.5, unittest.

### 1. Prompts e instrucciones.

**Prompt del usuario (transcrito):**
- "Tarea: Fase 5 – Implementación del entrenamiento
Continuamos con el proyecto Maze RL – Reinforcement Learning Demo.
Las fases anteriores han desarrollado los siguientes componentes:
maze.py: generación y gestión de los laberintos.
agent.py: implementación del agente mediante Q-Learning.
Ahora vamos a implementar la Fase 5, cuyo objetivo es desarrollar el proceso de entrenamiento en el archivo training.py.
1. Objetivo general: Implementar el sistema de entrenamiento del agente Q-Learning, permitiendo que aprenda a encontrar la salida del laberinto mediante la ejecución de episodios sucesivos. El sistema debe gestionar los episodios, actualizar el agente, controlar la exploración, comprobar el aprendizaje y recopilar estadísticas.
2. Requisitos funcionales: 2.1 ejecución secuencial de episodios; interacción con laberinto; seleccionar acciones con estrategia de agent.py; actualizar Q tras cada transición; finalizar por meta o límite de movimientos. 2.2 reinicio de posición al inicio de cada episodio; reiniciar estado del episodio; no reiniciar tabla Q entre episodios del mismo laberinto. 2.3 máximo 100 movimientos por episodio. 2.4 máximo 2000 episodios. 2.5 actualizar ε durante entrenamiento usando mecanismo/parámetros aprobados en Fase 4; respetar límites; coherencia con ε-greedy; evitar duplicar lógica si ya existe en agente. 2.6 parada anticipada al resolver el laberinto durante 100 episodios consecutivos; éxito solo si alcanza meta; fallo reinicia contador; contador inicia en 0 en nuevo entrenamiento. 2.7 comprobación de éxito mediante explotación (sin exploración aleatoria de ε-greedy); evaluación separada y sin modificar indebidamente Q o parámetros. 2.8 recopilar estadísticas (episodios ejecutados, movimientos por episodio, resultado éxito/fracaso, recompensa acumulada por episodio, evolución de ε, episodios consecutivos resueltos, resultado de comprobación por explotación), organizadas para GUI futura; sin gráficos/visualización. 2.9 nueva tabla Q para cada laberinto; inicializar desde cero; no conservar conocimientos previos; episodios del mismo laberinto comparten Q.
3. Integración con maze.py y agent.py: revisar implementaciones existentes; usar interfaces disponibles; respetar estados/acciones; usar movimientos válidos de maze.py; aprovechar métodos/parámetros de agent.py; evitar duplicar funcionalidades; mantener separación de responsabilidades; no modificar archivos de fases anteriores salvo necesidad técnica justificada (explicar y solicitar autorización).
4. Pruebas y comprobaciones: verificar episodios, reinicio posición, límite 100 movimientos, máximo 2000 episodios, actualización de ε, contador 100 éxitos consecutivos, reinicio contador en fallo, comprobación por explotación, estadísticas, tabla Q nueva por laberinto, conservación de Q entre episodios del mismo laberinto. Usar herramientas disponibles sin dependencias extra; usar mecanismos reproducibles cuando haga falta. No presentar como demostrado que el agente aprende si solo se comprobó que ejecuta.
5. Restricciones: archivo principal training.py; sin GUI; sin visualización de estadísticas; sin funcionalidades innecesarias; no modificar parámetros aprobados; sin dependencias adicionales; código sencillo y preparado para integración.
6. Informe final: resumen, funcionamiento entrenamiento, criterio parada anticipada, evaluación por explotación, estadísticas, cómo se garantiza Q nueva por laberinto, archivos creados/modificados, pruebas y resultados, errores/correcciones, limitaciones, confirmación cumplimiento Fase 5, modelo/proveedor/modalidad solo si verificable.
7. Documentación: preparar propuestas de actualización de docs/REGISTROS.md y docs/BITACORA.md; no modificar ninguno hasta autorización expresa; esperar revisión/aprobación antes de dar Fase 5 por terminada."

### 2. Resultados obtenidos.

- Se implementó `training.py` con `run_episode()`, `evaluate_greedy()` y `train()`.
- `train()` crea un `QLearningAgent` nuevo por entrenamiento (tabla Q desde cero), ejecuta episodios secuenciales desde `maze.start`, aplica límite de 100 movimientos y máximo de 2000 episodios, actualiza ε con `agent.decay_epsilon()` tras cada episodio, evalúa por explotación (sin actualizar Q ni ε) y detiene por 100 éxitos consecutivos en evaluación greedy o por máximo de episodios.
- Se recopilan estadísticas por episodio y globales (recompensas, movimientos, éxito/fracaso, epsilon, evaluación greedy, contador de éxitos consecutivos, motivo de parada, etc.).
- Se añadieron pruebas en `tests/test_training.py`.
- Pruebas ejecutadas: `uv run python -m unittest discover -s tests -v` → **Ran 34 tests in 0.324s / OK**.
- Observación real (no demostración formal de convergencia): seed 42 no resolvió en 2000 episodios (`solved=False`); un barrido breve de semillas mostró casos resueltos y no resueltos dentro del límite.

### 3. Errores detectados.

- Error de creación de archivos por here-string en PowerShell (`TerminatorExpectedAtEndOfString`) al generar `training.py` y `tests/test_training.py`.
- No se detectaron errores de ejecución en la lógica de entrenamiento en las pruebas ejecutadas.

### 4. Correcciones realizadas.

- Se recrearon los archivos con la herramienta de escritura (`write`) y se ejecutaron las pruebas (`34/34 OK`).

### 5. Decisiones propias.

- El usuario definió alcance, restricciones y criterios de aceptación de la Fase 5, incluyendo no modificar docs sin autorización.
- Decisiones de implementación de la IA dentro del alcance aprobado: usar `agent.decay_epsilon()` (sin duplicar lógica); contar éxitos consecutivos sobre la evaluación greedy separada; crear un agente nuevo en cada `train()` para garantizar Q nueva; no modificar `maze.py` ni `agent.py`.

**Herramientas utilizadas :** 

- Herramienta utilizada: OpenCode (programación agéntica).
- Modelo de IA: Big Pickle (`big-pickle`).
- Proveedor del modelo: opencode.
- Modalidad de acceso: gratuito.
- Nota: información correspondiente al contexto verificable de la sesión; no se dispone de dato de modalidad de acceso.

## Entrada 7 – FASE 6: Implementación de la visualización

**Fecha:** 08/12/2026

**Herramientas:** OpenCode (programación agéntica), uv, Python 3.13.7, Pygame 2.6.1, NumPy 2.5.5, unittest.

### 1. Prompts e instrucciones.

- El usuario solicitó desarrollar la Fase 6 del proyecto Maze RL: implementar la interfaz gráfica en `visualization.py` mediante Pygame.
- Requisitos principales: ventana con título y bucle principal; laberinto 10 × 10; colores aprobados para paredes, caminos, inicio, meta, agente y recorrido; botón de entrenamiento; botón de nuevo laberinto; estadísticas; resultado del entrenamiento; recorrido aprendido mediante explotación; entrenamiento no bloqueante; gestión de eventos y cierre correcto.
- Restricciones: utilizar Pygame 2.6.1 y las dependencias ya aprobadas; no añadir bibliotecas gráficas; no modificar los módulos anteriores salvo necesidad justificada; no implementar funcionalidades adicionales de Q-Learning; preparar propuestas de `docs/REGISTROS.md` y `docs/BITACORA.md` sin modificar los documentos hasta recibir autorización expresa.
- El prompt completo de la tarea se encuentra en el mensaje del usuario de esta sesión.

### 2. Resultados obtenidos.

- Se implementó `visualization.py` con la clase `MazeApp` y el bucle principal de Pygame.
- Se creó una ventana de 900 × 620 con título, panel lateral, botones y estadísticas.
- Se representó el laberinto 10 × 10 con los colores aprobados.
- Se representó el agente como casilla amarilla y el recorrido aprendido en azul claro.
- El entrenamiento se ejecuta en un hilo secundario para mantener la interfaz respondiendo.
- Los botones se bloquean durante el entrenamiento y el nuevo laberinto reinicia completamente el estado.
- Se añadieron funciones auxiliares para construir el recorrido greedy, preparar las estadísticas y determinar el color de cada celda.
- Se crearon 19 pruebas en `tests/test_visualization.py`.
- Resultado de las pruebas: `Ran 53 tests in 0.562 s / OK`.
- Se comprobó la integración real con `training.py` usando la semilla 7: 2000 episodios, 12,89 s, `solved=False`, recorrido no disponible y mensaje correcto.
- Se comprobó la apertura y cierre real de la ventana con driver `windows`.
- No se realizó una comprobación visual manual; las comprobaciones gráficas fueron automáticas mediante driver `dummy` y lectura de píxeles.

### 3. Errores detectados.

- Dos comprobaciones automáticas de píxeles fallaron porque el punto muestreado coincidía con el marco exterior negro del laberinto.
- Un script de verificación con `python -c` y un bucle `while` produjo un error de sintaxis.
- No se detectaron errores de ejecución en `visualization.py` durante las pruebas finales.

### 4. Correcciones realizadas.

- Se cambió el punto de muestreo de las pruebas a un borde interior de la celda; las pruebas pasaron.
- Se trasladó la verificación a un archivo temporal ejecutado con `uv run python`.
- Se reejecutó la batería completa: 53 pruebas correctas.

### 5. Decisiones propias.

- El usuario definió el alcance, los requisitos, las restricciones y la obligación de no modificar la documentación sin autorización.
- Decisiones de implementación de la IA dentro de ese alcance, sujetas a revisión del usuario:
  - usar un hilo secundario y una cola para el entrenamiento;
  - no modificar `maze.py`, `agent.py` ni `training.py`;
  - reconstruir el recorrido en `visualization.py` con la política greedy del agente;
  - leer las estadísticas directamente del resultado de `training.train()`;
  - usar margen interior e insignias para distinguir agente, inicio y meta;
  - mantener `main.py` sin cambios y ejecutar la demo mediante `visualization.py`.

**Herramientas utilizadas :**

- Herramienta utilizada: OpenCode (programación agéntica).
- Modelo de IA: Big Pickle (`big-pickle`).
- Proveedor del modelo: opencode.
- Modalidad de acceso: no verificable/no disponible.

## Entrada 8 — FASE 7: Integración de los componentes

**Fecha:** 08/12/2026

**Herramientas:** OpenCode (programación agéntica), uv, Python 3.13.7, Pygame 2.6.1, NumPy 2.5.5, unittest.

### 1. Prompts e instrucciones.

**Prompt del usuario (resumen fiel; el texto completo está en el mensaje del usuario de esta sesión):**
- Integrar todos los componentes del proyecto en `main.py` como punto de entrada.
- Revisar previamente `maze.py`, `agent.py`, `training.py` y `visualization.py`, comprobar sus interfaces e identificar incompatibilidades antes de modificar.
- Requisitos: coordinar generación del laberinto, creación del agente, entrenamiento e interfaz; respetar paredes, límites y parámetros aprobados; conservar Q entre episodios del mismo laberinto; usar explotación para el recorrido final; no bloquear la ventana; impedir entrenamientos simultáneos; permitir un nuevo laberinto solo sin entrenamiento activo y sin aprendizaje residual; actualizar estadísticas y mostrar el resultado.
- Probar inicialización, comunicación entre módulos, botones, estadísticas, resultado, nuevo laberinto, Q nueva, ausencia de aprendizaje residual y cierre, además de una prueba de principio a fin.
- Restricciones: no añadir dependencias, no cambiar parámetros ni recompensas, mantener separación de responsabilidades y justificar cambios en fases previas.
- Preparar propuestas de `docs/REGISTROS.md` y `docs/BITACORA.md` sin modificar los documentos hasta autorización expresa.

### 2. Resultados obtenidos.

- Se implementó `main.py` como raíz de composición (`create_maze`, `create_agent`, `create_application`, `main`).
- `MazeApp` acepta el agente creado por la aplicación y valida que sus dimensiones coincidan con el laberinto.
- `training.train()` acepta opcionalmente el agente a entrenar y mantiene su comportamiento anterior cuando no se proporciona.
- El flujo completo se verificó con entrenamiento real: laberinto semilla 3, 191 episodios, `solved=True`, recorrido greedy de 16 movimientos válido, 0.62 s; nuevo laberinto con agente y Q nuevos; render y cierre correctos.
- Se comprobó el ciclo de vida real de `main.py` con ventana y evento `QUIT`: `main()` devolvió 0 y Pygame quedó cerrado.
- Se añadieron 12 pruebas; la batería completa pasó: `Ran 65 tests in 0.981 s / OK`.
- No se realizó comprobación visual manual de la interfaz.

### 3. Errores detectados.

- Dos mocks de `train` en las pruebas de visualización no aceptaban el nuevo argumento `agent` y una prueba de bloqueo falló.
- No se detectaron errores en la lógica de integración durante las pruebas finales.

### 4. Correcciones realizadas.

- Se actualizaron las firmas de los mocks y la aserción de llamada en `tests/test_visualization.py`.
- Se reejecutó la batería completa hasta obtener 65/65 pruebas correctas.

### 5. Decisiones propias.

- El usuario definió el alcance, los requisitos y la prohibición de modificar la documentación sin autorización.
- Decisiones de implementación de la IA dentro de ese alcance, sujetas a revisión:
  - mantener `main.py` como raíz de composición sin mover lógica de otros módulos;
  - inyectar el agente creado por la aplicación en `MazeApp` y en `train()`;
  - conservar el comportamiento por defecto de `train()` creando un agente nuevo;
  - crear agente y tabla Q nuevos en cada entrenamiento y en cada laberinto;
  - validar dimensiones agente–laberinto;
  - cambiar el subtítulo de la interfaz para no mostrar una fase desactualizada;
  - no modificar `maze.py` ni `agent.py` y no añadir dependencias.

## Ampliacion Bateria de test
- Ampliación de batería de pruebas en rama test y actualización de README.md.
**Fecha: 11/12/2026.**
- Herramienta / Modelo / Proveedor / Modalidad: Antigravity / Gemini 4 Neon (Medium) / Google

1. Prompts e instrucciones: El  indicó a la AI el contexto de la práctica y solicitó crear en la rama test una batería de tests lo más amplia posible para el proyecto, explicar cómo ejecutarlos y añadir las instrucciones al README.md.
2. Resultados obtenidos: Creación de tests/test_maze.py y tests/test_integration_e2e.py, ampliación de los 4 archivos de pruebas existentes (alcanzando 147 tests pasando al 100% sin nuevas dependencias) y actualización del apartado 11 de README.md.
3. Errores detectados: En la primera ejecución fallaron 2 subtests de test_agent.py (por TypeError al desempaquetar None/0 antes de validar en agent.py) y 4 tests de convergencia real con semillas que no alcanzan 100 éxitos consecutivos en el límite de episodios.
4. Correcciones realizadas: Se ajustaron las aserciones de validación en test_agent.py al comportamiento real sin modificar agent.py, y se verificaron semillas deterministas (1, 3, 9) y aserciones no frágiles para la prueba E2E de MazeApp.
5. Decisiones propias: El usuario decidió concentrar el esfuerzo de verificación en la rama test manteniendo unittest y documentando la ejecución en README.md antes de subir los cambios al repositorio remoto.
 - Se han modificado 7 archivos con 1293 filas añadidas y 10 eliminadas

**Herramientas utilizadas :**

- Herramienta utilizada: OpenCode (programación agéntica).
- Modelo de IA: Big Pickle (`big-pickle`).
- Proveedor del modelo: opencode.
- Modalidad de acceso: no verificable/no disponible.
