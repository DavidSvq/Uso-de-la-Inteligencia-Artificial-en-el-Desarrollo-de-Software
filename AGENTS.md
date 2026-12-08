
# AGENTS.md

# Instrucciones para agentes de IA - Maze RL

## 1. Descripción del proyecto

El proyecto consiste en desarrollar una aplicación interactiva denominada **Maze RL – Reinforcement Learning Demo**.

La aplicación permitirá que un agente aprenda a encontrar la salida de un laberinto mediante aprendizaje por refuerzo, utilizando el algoritmo Q-Learning.

El desarrollo se realizará principalmente con Python, utilizando Pygame para la representación gráfica y NumPy para las operaciones matriciales.

El objetivo es construir una demo funcional, sencilla y didáctica que permita observar el funcionamiento del aprendizaje por refuerzo.

## 2. Objetivos del agente de programación

El agente deberá colaborar en el desarrollo del proyecto siguiendo estas prioridades:

- Implementar correctamente el algoritmo Q-Learning.
- Desarrollar un generador de laberintos aleatorios que garantice la existencia de una solución.
- Crear una interfaz gráfica sencilla e intuitiva.
- Mantener el código organizado y modular.
- Evitar funcionalidades innecesarias.
- Comprobar el funcionamiento del código mediante pruebas.
- Documentar los cambios y las decisiones técnicas relevantes.

## 3. Tecnologías permitidas

Las tecnologías principales del proyecto son:

| Tecnología | Utilización |
|---|---|
| Python | Lenguaje principal de programación. |
| Pygame | Interfaz gráfica y visualización del laberinto. |
| NumPy | Operaciones matriciales y gestión de la tabla Q. |
| Git | Control de versiones. |
| GitHub | Alojamiento y seguimiento del proyecto. |

No incorporar bibliotecas, frameworks o dependencias adicionales sin consultar previamente.


### 3.1. Versiones del entorno de desarrollo

Se utilizarán las siguientes versiones:

| Tecnología | Versión |
|---|---|
| Python | 3.13.7 |
| Pygame | 2.6.1 |
| NumPy | 2.5.5 |
| Git | 2.49.0.windows.1 |

El proyecto se desarrollará en un entorno Windows.

Se deberán respetar estas versiones y no actualizarlas ni sustituirlas sin autorización.


### 3.2. Gestión del entorno virtual y dependencias

Se utilizará **uv** como herramienta para gestionar el entorno virtual y las dependencias del proyecto.

Se seguirán estas convenciones:

- El entorno virtual se ubicará en la carpeta `.venv/` en la raíz del proyecto.
- El archivo `pyproject.toml` contendrá la configuración del proyecto y sus dependencias.
- El archivo `uv.lock` registrará las versiones exactas de las dependencias para garantizar la reproducibilidad.
- Las dependencias se instalarán y gestionarán mediante uv.
- La ejecución de la aplicación se realizará utilizando `uv run`.
- No se instalarán dependencias globalmente ni se modificarán las versiones aprobadas sin autorización.
- La carpeta `.venv/` no deberá incluirse en el repositorio de GitHub.

## 4. Configuración del proyecto

Se utilizará el algoritmo **Recursive Backtracking** para generar laberintos aleatorios.

Las dimensiones del laberinto serán fijas:

- Filas: 10.
- Columnas: 10.
- Total: 100 casillas.

El laberinto se generará aleatoriamente y deberá garantizarse que exista al menos un camino válido entre la posición inicial y la meta.

Cada nuevo laberinto implicará comenzar un entrenamiento desde cero, sin conservar la tabla Q del laberinto anterior.

## 5. Implementación de Q-Learning

El algoritmo utilizado será Q-Learning.

### 5.1. Acciones disponibles

El agente dispondrá de cuatro acciones:

| Acción | Movimiento |
|---|---|
| 0 | Arriba |
| 1 | Abajo |
| 2 | Izquierda |
| 3 | Derecha |

Comportamiento:

- Si la casilla de destino está libre, el agente se desplazará.
- Si intenta desplazarse contra una pared, permanecerá en la misma posición.
- Si alcanza la meta, finalizará el episodio.

### 5.2. Representación de los estados

Cada estado del agente estará representado mediante sus coordenadas dentro del laberinto, utilizando el formato `(fila, columna)`.

La tabla Q tendrá dimensiones 10 × 10 × 4, representando las 100 posiciones posibles y las cuatro acciones disponibles.

Las paredes no serán estados transitables y el agente no podrá ocuparlas.

### 5.3. Sistema de recompensas

Se utilizarán los siguientes valores:

| Situación | Recompensa |
|---|---:|
| Alcanzar la meta | +100 |
| Intentar atravesar una pared | -5 |
| Realizar un movimiento válido | -1 |

No modificar estos valores sin autorización.

### 5.4. Parámetros de entrenamiento

| Parámetro | Valor |
|---|---:|
| Episodios máximos | 2.000 |
| Movimientos máximos por episodio | 100 |
| Learning Rate (α) | 0,1 |
| Discount Factor (γ) | 0,9 |
| Epsilon inicial | 1,0 |
| Epsilon mínimo | 0,01 |
| Decaimiento de epsilon | 0,995 |

### 5.5. Estrategia de exploración

Se utilizará una estrategia ε-greedy.

El agente deberá alternar entre:

- Exploración: seleccionar una acción aleatoria.
- Explotación: seleccionar la acción con mayor valor Q conocido.

La exploración disminuirá progresivamente durante el entrenamiento.

### 5.6. Finalización del entrenamiento

El entrenamiento finalizará cuando se cumpla alguna de estas condiciones:

- Se alcancen los 2.000 episodios.
- El agente consiga resolver el laberinto durante 100 episodios consecutivos.

Para comprobar la segunda condición se utilizará la política de explotación, sin introducir movimientos aleatorios durante la evaluación.

## 6. Estructura del proyecto

Se deberá respetar la siguiente organización:

```text
maze-rl/
│
├── .venv/
│
├── main.py
├── maze.py
├── agent.py
├── training.py
├── visualization.py
│
├── pyproject.toml
├── uv.lock
├── .gitignore
├── README.md
└── AGENTS.md
```

Responsabilidades:

- **main.py:** punto de entrada y coordinación general de la aplicación.
- **maze.py:** generación del laberinto y gestión del entorno.
- **agent.py:** implementación del agente y algoritmo Q-Learning.
- **training.py:** ejecución y control de los episodios de entrenamiento.
- **visualization.py:** representación gráfica mediante Pygame.
- **pyproject.toml:** configuración del proyecto y declaración de dependencias.
- **uv.lock:** bloqueo de versiones exactas de las dependencias.
- **.gitignore:** archivos y directorios que Git debe ignorar.
- **.venv/:** entorno virtual local, no incluido en GitHub.
- **README.md:** documentación del proyecto.
- **AGENTS.md:** instrucciones para los agentes de programación.

No concentrar toda la lógica en un único archivo.

## 7. Interfaz gráfica

La interfaz deberá ser sencilla y permitir:

- Visualizar el laberinto.
- Identificar las paredes y los caminos transitables.
- Identificar la posición inicial y la meta.
- Iniciar el entrenamiento mediante un botón.
- Visualizar el recorrido aprendido por el agente.
- Consultar estadísticas básicas del entrenamiento.
- Generar un nuevo laberinto.

No añadir opciones, menús o funcionalidades adicionales sin autorización.

### Representación visual

El laberinto se representará mediante una cuadrícula de 10 × 10 casillas de tamaño uniforme.

Se utilizará la siguiente distribución de colores:

| Elemento | Color |
|---|---|
| Caminos | Blanco |
| Paredes | Gris oscuro |
| Posición inicial | Azul |
| Meta | Verde |
| Agente | Amarillo |
| Recorrido aprendido | Azul claro |

### Funcionamiento de la visualización

El entrenamiento se ejecutará automáticamente al pulsar el botón correspondiente.

No se visualizarán los movimientos individuales del agente durante los episodios de entrenamiento.

Una vez finalizado el entrenamiento, se mostrará el recorrido aprendido por el agente y las estadísticas básicas del proceso.

## 8. Estadísticas del entrenamiento

La aplicación deberá mostrar información básica que permita observar el resultado del aprendizaje.

Se contemplan los siguientes datos:

- Número de episodios ejecutados.
- Número de movimientos realizados.
- Resultado del entrenamiento.
- Si el agente ha conseguido alcanzar la meta.

No incorporar gráficos o estadísticas avanzadas que no sean necesarios para la demo.

## 9. Organización y calidad del código

El código deberá cumplir las siguientes recomendaciones:

- Utilizar nombres de variables y funciones descriptivos.
- Mantener las responsabilidades separadas entre archivos.
- Evitar duplicaciones innecesarias.
- Utilizar funciones y clases cuando aporten claridad.
- Añadir comentarios cuando ayuden a comprender la lógica.
- Evitar código innecesariamente complejo.
- Mantener las dependencias al mínimo.

El código debe ser comprensible y fácil de mantener, priorizando la claridad frente a soluciones excesivamente sofisticadas.

## 10. Testing y verificación

Antes de considerar terminada una funcionalidad, comprobar que funciona correctamente.

Se deberán verificar, como mínimo:

- Que el generador crea laberintos válidos.
- Que todos los laberintos generados tienen solución.
- Que el agente respeta los límites del entorno.
- Que las recompensas se aplican correctamente.
- Que la tabla Q se actualiza durante el entrenamiento.
- Que los episodios finalizan correctamente.
- Que se respetan los criterios de finalización.
- Que se puede generar un nuevo laberinto y comenzar desde cero.
- Que la interfaz gráfica funciona correctamente.

No dar por correcta una funcionalidad únicamente porque el código se haya generado sin errores.

## 11. Uso responsable de la IA

El agente de programación deberá actuar como herramienta de apoyo y no tomar decisiones de diseño por su cuenta.

Instrucciones obligatorias:

- No modificar las decisiones técnicas aprobadas sin consultar previamente.
- No añadir funcionalidades que no se hayan solicitado.
- No incorporar dependencias adicionales sin autorización.
- No cambiar los parámetros de Q-Learning sin autorización.
- No eliminar código funcional sin justificarlo.
- No realizar refactorizaciones importantes sin consultar.
- Explicar los cambios realizados.
- Informar de los errores encontrados y de las posibles soluciones.
- No afirmar que una funcionalidad funciona sin haberla comprobado.

Si existe alguna ambigüedad o falta una decisión técnica necesaria, deberá detenerse y consultar antes de continuar.


### Documentación de uso de IA

El proyecto mantendrá dos documentos diferenciados para registrar el uso de herramientas de Inteligencia Artificial durante el desarrollo:

- `docs/REGISTROS.md`: trazabilidad técnica detallada de las intervenciones de IA.
- `docs/BITACORA.md`: documentación académica del proceso de utilización de IA.

Ambos documentos deben mantenerse coherentes, sin inventar información y sin atribuir resultados a modelos que no puedan verificarse. Si una fecha, modelo, proveedor, modalidad de acceso u otro dato no puede confirmarse, se indicará expresamente como no verificable/no disponible.


#### REGISTROS.md (trazabilidad técnica)

- **Ubicación:** `docs/REGISTROS.md`.
- **Finalidad:** documentar detalladamente las intervenciones de IA durante el desarrollo, permitiendo reconstruir la evolución técnica del proyecto y conocer las intervenciones realizadas por las herramientas de IA.

Cada registro debe recoger, cuando corresponda:

- Fase y tarea.
- Fecha.
- Herramientas utilizadas.
- Modelo de IA utilizado.
- Proveedor.
- Modalidad de acceso, cuando pueda verificarse.
- Archivos creados, modificados o eliminados.
- Descripción detallada de los cambios realizados.
- Funcionalidades implementadas.
- Pruebas ejecutadas y resultados.
- Errores detectados y correcciones realizadas.
- Problemas pendientes y limitaciones.
- Decisiones técnicas y justificaciones.
- Prompts e instrucciones relevantes.

Los registros deben organizarse cronológicamente y diferenciarse por fase y tarea. No se deben confundir tareas planificadas con tareas ejecutadas.


#### BITACORA.md (documentación académica)

- **Ubicación:** `docs/BITACORA.md`.
- **Finalidad:** documentar académicamente el proceso de utilización de IA durante el desarrollo.

BITACORA.md mantiene su finalidad académica y debe respetar obligatoriamente los cinco apartados establecidos:

1. Prompts e instrucciones.
2. Resultados obtenidos.
3. Errores detectados.
4. Correcciones realizadas.
5. Decisiones propias.

Cada entrada deberá identificar la fase o tarea, la fecha y las herramientas utilizadas. Además, cuando pueda verificarse, deberá registrar:

1. Nombre de la herramienta (OpenCode, ChatGPT, etc.).
2. Nombre exacto del modelo de IA utilizado.
3. Proveedor del modelo.
4. Modalidad de acceso (gratuita o de pago), cuando se conozca.

En particular, cuando se utilice OpenCode:

- Registrar OpenCode como herramienta de programación agéntica.
- Identificar el modelo concreto que ha utilizado.
- Registrar el proveedor del modelo.
- Si se cambia de modelo durante una misma tarea, identificar qué modelo se utilizó en cada actividad cuando pueda determinarse.

No confundir OpenCode, que es la herramienta, con el modelo de IA que utiliza.

Los prompts importantes deberán conservarse completos. Los prompts rutinarios podrán resumirse fielmente. No se permitirá sustituir estos apartados por una simple lista de tareas realizadas. La entrada deberá distinguir claramente entre las acciones realizadas por la IA y las decisiones tomadas por el usuario. Si alguno de los cinco apartados no tiene contenido relevante, se indicará expresamente, sin inventar información.


#### Procedimiento de actualización al finalizar cada tarea

Al finalizar cada tarea de desarrollo, el agente deberá:

1. Informar de las tareas realizadas y los archivos modificados.
2. Preparar una propuesta de actualización de `docs/REGISTROS.md`.
3. Preparar una propuesta de actualización de `docs/BITACORA.md`.
4. Presentar ambas propuestas por separado.
5. Esperar autorización expresa del usuario antes de modificar cualquiera de los documentos.

Una vez recibida la autorización expresa, podrá actualizar los documentos autorizados. No deberá modificar directamente `REGISTROS.md` ni `BITACORA.md` sin autorización del usuario. No deberá inventar prompts, errores, resultados, decisiones ni datos de modelos que no se hayan producido o no puedan verificarse.

## 12. Forma de trabajo

El desarrollo se realizará de manera progresiva.

Para cada tarea:

1. Analizar qué se solicita.
2. Revisar los archivos relacionados.
3. Explicar brevemente el enfoque propuesto.
4. Esperar confirmación cuando implique decisiones técnicas nuevas.
5. Implementar únicamente lo aprobado.
6. Ejecutar las pruebas correspondientes.
7. Informar de los cambios y resultados.

No desarrollar toda la aplicación de una sola vez.

El objetivo es construir el proyecto paso a paso, manteniendo el control humano sobre las decisiones y utilizando la IA como apoyo durante todo el proceso.
