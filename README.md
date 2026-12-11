# Proyecto de Inteligencia Artificial Aplicada al Desarrollo Informático

## 1. Descripción del proyecto

**Nombre del proyecto:** Uso de IA en el entorno laboral.

**Descripción:**

Este proyecto se desarrolla como parte de una práctica sobre la aplicación de herramientas de Inteligencia Artificial en el ciclo de vida del desarrollo de software.

El objetivo es investigar y utilizar diferentes herramientas de IA para desarrollar una pequeña demostración funcional (demo), aplicando uno de los paradigmas clásicos de aprendizaje automático:

- Aprendizaje supervisado.
- Aprendizaje no supervisado.
- Aprendizaje por refuerzo.

Durante el desarrollo se analizarán las ventajas, limitaciones y riesgos de las herramientas utilizadas, así como su impacto en el proceso de desarrollo.

## 2. Objetivos

- Investigar y comparar herramientas actuales de Inteligencia Artificial aplicadas al desarrollo informático.
- Analizar sus ventajas, limitaciones y posibles riesgos técnicos.
- Diseñar y desarrollar una demo funcional basada en un paradigma clásico de aprendizaje automático.
- Utilizar herramientas de IA como apoyo durante el desarrollo.
- Gestionar el código y los avances mediante Git y GitHub.
- Documentar el proceso y evaluar críticamente los resultados obtenidos.

## 3. Problema que resuelve el proyecto

El proyecto **Maze RL – Reinforcement Learning Demo** aborda el problema de encontrar un camino válido desde una posición inicial hasta una salida dentro de un laberinto, utilizando un agente que aprende de forma autónoma mediante aprendizaje por refuerzo.

La aplicación permitirá visualizar cómo un agente aprende progresivamente a desplazarse por un entorno con obstáculos, tomando decisiones a partir de las experiencias obtenidas durante el entrenamiento.

El laberinto se generará aleatoriamente y tendrá unas dimensiones fijas de 10 × 10 casillas. Se garantizará que siempre exista un camino válido entre la posición inicial y la meta.

El agente deberá aprender a encontrar la salida evitando los obstáculos y tratando de utilizar el menor número de movimientos posible. Para ello, recibirá recompensas y penalizaciones en función de las acciones que realice.

La finalidad principal del proyecto es demostrar de forma práctica y visual cómo funciona el aprendizaje por refuerzo mediante el algoritmo Q-Learning, permitiendo observar cómo un agente aprende a resolver un problema mediante la interacción con su entorno.

Además, la aplicación permitirá generar nuevos laberintos y realizar entrenamientos desde cero, facilitando la observación del comportamiento del algoritmo ante diferentes entornos.


## 4. Paradigma y algoritmo de aprendizaje

**Paradigma elegido:** Aprendizaje por refuerzo (Reinforcement Learning).

**Algoritmo:** Q-Learning.

**Datos o entorno de entrenamiento:**

El entorno de entrenamiento será un laberinto generado aleatoriamente de dimensiones fijas de 10 × 10 casillas. Estará compuesto por paredes, caminos transitables, una posición inicial y una meta.

Se garantizará que siempre exista un camino válido entre el inicio y la salida.

El agente interactuará directamente con el entorno mediante cuatro acciones posibles:

- Arriba.
- Abajo.
- Izquierda.
- Derecha.

Si el agente intenta desplazarse contra una pared, permanecerá en su posición. Si alcanza la meta, el episodio finalizará.

**Sistema de recompensas:**

Para orientar el aprendizaje del agente se utilizará el siguiente sistema:

| Situación | Recompensa |
|---|---:|
| Alcanza la meta | +100 |
| Intenta atravesar una pared | -5 |
| Realiza un movimiento válido | -1 |

Este sistema incentivará al agente a encontrar la salida utilizando el menor número de movimientos posible y evitando movimientos innecesarios.

**Configuración del entrenamiento:**

El entrenamiento se realizará automáticamente mediante un botón de la aplicación, utilizando los siguientes parámetros:

| Parámetro | Valor |
|---|---:|
| Número máximo de episodios | 2.000 |
| Movimientos máximos por episodio | 100 |
| Tasa de aprendizaje (α) | 0,1 |
| Factor de descuento (γ) | 0,9 |
| Exploración inicial (ε) | 1,0 |
| Exploración mínima (ε) | 0,01 |
| Decaimiento de exploración | 0,995 |

Se utilizará una estrategia ε-greedy, que permitirá al agente alternar entre la exploración de movimientos aleatorios y la selección de la mejor acción conocida según su tabla Q.

La exploración disminuirá progresivamente durante el entrenamiento, permitiendo que el agente aproveche cada vez más los conocimientos adquiridos.

Cada episodio comenzará desde la posición inicial del laberinto y finalizará cuando el agente alcance la meta o supere el límite máximo de movimientos.

**Criterios de finalización:**

El entrenamiento finalizará cuando se cumpla cualquiera de las siguientes condiciones:

- Se alcancen los 2.000 episodios máximos.
- El agente consiga alcanzar la meta durante 100 episodios consecutivos.

**Proceso de entrenamiento y evaluación:**

Al iniciar el entrenamiento, el agente comenzará con una tabla Q sin conocimientos previos. Durante cada episodio interactuará con el laberinto, seleccionando acciones y actualizando los valores de su tabla Q en función de las recompensas obtenidas.

Una vez finalizado el entrenamiento, se mostrará el recorrido aprendido por el agente y se presentarán estadísticas básicas, como el número de episodios ejecutados y los movimientos realizados.

Cada nuevo laberinto generado implicará reiniciar la tabla Q y realizar un entrenamiento desde cero, sin conservar los conocimientos de entrenamientos anteriores.

### Tecnologías de desarrollo

Para desarrollar la aplicación se utilizarán las siguientes tecnologías:

| Tecnología | Finalidad |
|---|---|
| Python | Lenguaje principal para desarrollar la aplicación e implementar el algoritmo Q-Learning. |
| Pygame | Creación de la interfaz gráfica y representación visual del laberinto y del agente. |
| NumPy | Gestión de matrices y operaciones necesarias para trabajar con la tabla Q. |
| Git | Control de versiones y seguimiento de los cambios realizados durante el desarrollo. |
| GitHub | Alojamiento del repositorio, organización del proyecto y seguimiento de los avances. |

Se ha optado por utilizar tecnologías sencillas y adecuadas para las características de la demo, evitando incorporar dependencias innecesarias.

## 5. Herramientas de Inteligencia Artificial

| Herramienta | Categoría | Finalidad |
|---|---|---|
| ChatGPT (versión web) | Asistente conversacional de IA | Apoyo en consultas técnicas, investigación y resolución de dudas. |
| OpenCode| Programación agéntica | Desarrollo, depuración, testing, documentación y revisión de código.|
| Pendiente | Pendiente | Pendiente |

### ChatGPT


**Categoría:** Asistente conversacional e investigación técnica.


**Propósito principal:**


ChatGPT es un asistente conversacional basado en inteligencia artificial generativa, desarrollado por OpenAI. Se utiliza como apoyo durante el desarrollo de software para resolver consultas técnicas, investigar tecnologías, explicar conceptos, analizar errores y proporcionar orientación en la toma de decisiones.


**Integración en el flujo de trabajo:**


Se utiliza mediante su interfaz web, interactuando a través de instrucciones en lenguaje natural (*prompts*). En este proyecto se emplea como asistente externo al entorno de programación para investigar tecnologías, resolver dudas y revisar documentación.


**Ventajas:**
- Facilita la resolución de dudas técnicas.
- Acelera la investigación y comprensión de nuevas tecnologías.
- Ayuda a identificar errores y buscar soluciones.
- Permite generar y revisar código y documentación.


**Limitaciones y riesgos:**
- Puede generar información incorrecta o inventada (alucinaciones).
- El código y las soluciones propuestas requieren validación.
- Puede proporcionar información desactualizada.
- Presenta límites de uso en el plan gratuito.
- Es necesario controlar la información compartida por motivos de privacidad y seguridad.




### OpenCode


**Categoría:** Programación asistida y programación agéntica (Agent Coding).


**Propósito principal:**


OpenCode es un agente de programación basado en inteligencia artificial y de código abierto que permite analizar, generar y modificar código directamente sobre un proyecto. Puede ejecutar comandos, ayudar a depurar errores, generar pruebas y elaborar documentación técnica.


**Integración en el flujo de trabajo:**


Se utiliza principalmente desde la terminal (CLI), aunque también dispone de aplicación de escritorio e integración con entornos de desarrollo. Trabaja directamente sobre los archivos del proyecto y permite interactuar con diferentes modelos de inteligencia artificial mediante instrucciones en lenguaje natural.


En este proyecto se utilizará para desarrollar la demo, generar y ejecutar pruebas, depurar errores y elaborar documentación. Inicialmente se emplearán modelos gratuitos.

**Ventajas:**
- Es una herramienta de código abierto.
- Permite utilizar diferentes modelos y proveedores de IA.
- Trabaja directamente sobre los archivos del proyecto.
- Puede ejecutar comandos y pruebas.
- Permite configurar agentes especializados para distintas tareas.
- Facilita la automatización de tareas de desarrollo.

**Limitaciones y riesgos:**
- La calidad del código depende del modelo utilizado.
- Los modelos gratuitos pueden tener límites de uso.
- Puede introducir errores o modificar incorrectamente archivos.
- La ejecución de comandos requiere controlar los permisos.
- Es necesario revisar y validar el código generado.
- La privacidad depende también del proveedor del modelo utilizado.

## 6. Requisitos del proyecto

**Pendiente de definir.**

En este apartado se indicarán los requisitos de software y hardware necesarios para ejecutar la aplicación.

Se incluirán, cuando corresponda:

- Versión del lenguaje de programación.
- Dependencias y bibliotecas necesarias.
- Herramientas de desarrollo.
- Requisitos adicionales.

## 7. Instalación

**Pendiente de completar cuando se defina la tecnología del proyecto.**

Se documentarán los pasos necesarios para descargar el código fuente, instalar las dependencias y preparar el entorno de ejecución.

## 8. Ejecución de la demo

**Pendiente de completar.**

Se incluirán las instrucciones necesarias para ejecutar la aplicación y comprobar sus funcionalidades principales.

## 9. Estructura del repositorio

**Pendiente de definir durante el desarrollo.**

La estructura definitiva del repositorio se documentará conforme se incorporen los archivos, módulos, datos y documentación del proyecto.

## 10. Bitácora de uso de herramientas de IA

Durante el desarrollo se mantendrá un registro de la utilización de las herramientas de Inteligencia Artificial.

Este documento tiene como finalidad registrar las tareas delegadas a las herramientas de IA, los resultados obtenidos, los errores detectados, las correcciones aplicadas y las decisiones técnicas tomadas durante el desarrollo del proyecto.

El registro detallado de las entradas se encuentra en el archivo [BITACORA.md](/docs/BITACORA.md).

Cada entrada deberá incluir los cinco apartados obligatorios:

1. Prompts e instrucciones.
2. Resultados obtenidos.
3. Errores detectados.
4. Correcciones realizadas.
5. Decisiones propias.

Cada entrada deberá identificar la fase o tarea, la fecha y las herramientas utilizadas.

Las entradas se incorporarán al BITACORA.md después de la revisión y aprobación del usuario.

## 11. Verificación y demostración

El proyecto cuenta con una batería de pruebas automatizadas basada en `unittest` (biblioteca estándar de Python, sin dependencias adicionales) ubicada en la carpeta `tests/`.

### Módulos de prueba incluidos

- `tests/test_maze.py`: pruebas unitarias y de estrés (100 laberintos aleatorios) del generador *Recursive Backtracking*, límites, movimientos, conectividad BFS, validación y salida ASCII.
- `tests/test_agent.py`: pruebas de la tabla Q, hiperparámetros, recompensas, estrategia ε-greedy, ecuación de actualización Q-Learning, decaimiento de ε y casos límite.
- `tests/test_training.py`: pruebas de episodios, evaluación *greedy*, criterios de parada (2.000 episodios y 100 éxitos consecutivos), reproducibilidad, reinicio de tabla Q y convergencia real.
- `tests/test_visualization.py`: pruebas de la interfaz Pygame en modo *headless* (`SDL_VIDEODRIVER=dummy`), colores, reconstrucción de recorrido, estadísticas, eventos de teclado/ratón y manejo de errores en hilo de fondo.
- `tests/test_main.py`: pruebas del punto de entrada, factorías y ciclo completo de eventos de la aplicación.
- `tests/test_integration_e2e.py`: pruebas de integración extremo a extremo (sin *mocks*) que verifican el flujo completo de generación, entrenamiento real, recorrido aprendido y reinicio con nuevo laberinto.

### Cómo ejecutar los tests

Desde la raíz del proyecto, utilizando `uv` (gestor de entorno y dependencias del proyecto):

- **Ejecutar toda la batería de tests (modo detallado):**

```powershell
uv run python -m unittest discover -s tests -v
```

- **Ejecutar un archivo de tests concreto:**

```powershell
uv run python -m unittest tests/test_maze.py -v
uv run python -m unittest tests/test_agent.py -v
uv run python -m unittest tests/test_training.py -v
uv run python -m unittest tests/test_visualization.py -v
uv run python -m unittest tests/test_main.py -v
uv run python -m unittest tests/test_integration_e2e.py -v
```

- **Ejecutar una clase o un test individual:**

```powershell
uv run python -m unittest tests.test_maze.TestMazeGeneration -v
uv run python -m unittest tests.test_maze.TestMazeGeneration.test_stress_100_random_mazes_are_valid_and_solvable -v
```

- **Alternativa usando directamente el entorno virtual `.venv` (si ya está creado):**

```powershell
.venv\Scripts\python.exe -m unittest discover -s tests -v
```

> **Nota:** Las pruebas de visualización e integración configuran automáticamente `SDL_VIDEODRIVER=dummy` y `SDL_AUDIODRIVER=dummy`, por lo que pueden ejecutarse sin abrir ventanas gráficas.

### Capturas de pantalla o vídeo de demostración

**Pendiente de completar.**

## 12. Evaluación y conclusiones

**Pendiente de completar.**

Se realizará una valoración final del proyecto teniendo en cuenta:

- Calidad y funcionamiento de la demo.
- Resultados del algoritmo de aprendizaje seleccionado.
- Utilidad real de las herramientas de IA.
- Ventajas y limitaciones observadas.
- Riesgos relacionados con privacidad, seguridad y mantenibilidad.
- Importancia de la supervisión y el criterio humano durante el desarrollo.

---

**Estado del proyecto:** En fase inicial de configuración del repositorio.

**Autores:** David Romero y Endika Perez.

**Fecha de inicio:** 07/12/2026
**Fecha de fin:** Pendiente de completar.
