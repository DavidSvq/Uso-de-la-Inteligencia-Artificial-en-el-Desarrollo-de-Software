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
| OpenCode | Programación agéntica | Desarrollo, depuración, testing, documentación y revisión de código. |
| Antigravity (con Gemini) | Entorno de desarrollo agéntico | Ampliación de pruebas automatizadas, verificación E2E y redacción de documentación. |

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

### Antigravity (con Gemini)

**Categoría:** Programación asistida y entorno de desarrollo agéntico (*Agent Coding*).

**Propósito principal:**

Antigravity es un entorno de desarrollo con agente de inteligencia artificial desarrollado por Google, impulsado por modelos de la familia Gemini. Permite analizar el repositorio completo, editar archivos, ejecutar comandos y pruebas automatizadas, y asistir en tareas de verificación y documentación técnica.

**Integración en el flujo de trabajo:**

En este proyecto se ha utilizado directamente sobre el espacio de trabajo local junto con modelos Gemini para ampliar la batería de pruebas automatizadas (pasando de 65 a 147 tests con `unittest`, incluyendo pruebas de estrés y de integración extremo a extremo), revisar el estado del repositorio y completar la documentación final en `README.md`.

**Ventajas:**
- Integración directa con el repositorio, la terminal y las herramientas de verificación.
- Rapidez para analizar múltiples módulos y generar pruebas exhaustivas sin añadir dependencias externas.
- Capacidad de ejecutar la batería de tests y corregir fallos de forma iterativa.
- Seguimiento de las directrices del proyecto definidas en `AGENTS.md`.

**Limitaciones y riesgos:**
- Las propuestas de código y documentación requieren siempre revisión y validación humana.
- Dependencia de la disponibilidad del servicio y del modelo seleccionado.
- Puede introducir suposiciones incorrectas si no se contrastan con la ejecución real del código y los tests.
- Es necesario supervisar los comandos ejecutados y controlar la información compartida en el entorno.

## 6. Requisitos del proyecto

Para ejecutar y probar la aplicación se requieren los siguientes elementos:

- **Sistema operativo:** Windows (entorno utilizado para el desarrollo y la verificación del proyecto).
- **Lenguaje de programación:** Python `3.13.7` (especificado como `>=3.13.7,<3.14` en `pyproject.toml` y fijado en `.python-version`).
- **Dependencias de Python:**
  - `pygame == 2.6.1` (interfaz gráfica y gestión de eventos).
  - `numpy == 2.5.5` (gestión matricial de la tabla Q).
- **Gestión de entorno y paquetes:** `uv` (gestor del entorno virtual `.venv/` y sincronización reproducible a partir de `pyproject.toml` y `uv.lock`).
- **Control de versiones:** Git (`2.49.0.windows.1`).
- **Requisitos de hardware:** Ordenador convencional con entorno gráfico compatible con SDL/Pygame. No se requiere tarjeta gráfica dedicada ni aceleración por GPU.

## 7. Instalación

Sigue estos pasos desde la terminal (PowerShell) para preparar el proyecto en local:

1. **Clonar el repositorio:**

```powershell
git clone https://github.com/DavidSvq/Uso-de-la-Inteligencia-Artificial-en-el-Desarrollo-de-Software.git
cd Uso-de-la-Inteligencia-Artificial-en-el-Desarrollo-de-Software
```

2. **Instalar `uv` (si no está instalado en el sistema):**

```powershell
winget install --id=astral-sh.uv -e
```

3. **Crear el entorno virtual e instalar las dependencias exactas del proyecto:**

```powershell
uv sync
```

Este comando crea automáticamente el entorno virtual en `.venv/` con la versión de Python configurada (`3.13.7`) e instala `pygame 2.6.1` y `numpy 2.5.5` respetando el archivo `uv.lock`.

## 8. Ejecución de la demo

Para iniciar la aplicación gráfica desde la raíz del proyecto, ejecuta:

```powershell
uv run python main.py
```

Alternativamente, si el entorno virtual `.venv` ya está creado:

```powershell
.venv\Scripts\python.exe main.py
```

### Uso de la interfaz

- Al arrancar, la aplicación genera un laberinto aleatorio de 10 × 10 casillas con solución garantizada y muestra los elementos diferenciados por color: caminos transitables (blanco), paredes (oscuro), posición inicial (`I`, azul), meta (`M`, verde) y agente (amarillo).
- **Botón `Iniciar entrenamiento`:** lanza automáticamente el entrenamiento Q-Learning en un hilo en segundo plano sin bloquear la ventana. Al terminar, muestra el recorrido aprendido en azul claro (evaluado mediante política de explotación) y las estadísticas del proceso (estado, episodios ejecutados, movimientos y si se alcanzó la meta).
- **Botón `Nuevo laberinto`:** genera un nuevo laberinto aleatorio y reinicia por completo el agente y su tabla Q desde cero (disponible cuando no hay un entrenamiento en curso).
- **Cierre de la aplicación:** se puede cerrar mediante el botón de cierre de la ventana o pulsando la tecla `Esc`.

## 9. Estructura del repositorio

```text
Uso-de-la-Inteligencia-Artificial-en-el-Desarrollo-de-Software/
│
├── .venv/                       # Entorno virtual local gestionado por uv (excluido de Git)
├── docs/
│   ├── BITACORA.md              # Documentación académica del uso de herramientas de IA
│   └── REGISTROS.md             # Trazabilidad técnica detallada de las intervenciones de IA
├── tests/
│   ├── __init__.py
│   ├── test_maze.py             # Pruebas unitarias y de estrés del generador de laberintos
│   ├── test_agent.py            # Pruebas de la tabla Q, recompensas y algoritmo Q-Learning
│   ├── test_training.py         # Pruebas de episodios, criterios de parada y convergencia
│   ├── test_visualization.py    # Pruebas de la interfaz Pygame en modo headless
│   ├── test_main.py             # Pruebas del punto de entrada y ciclo de vida
│   └── test_integration_e2e.py  # Pruebas de integración extremo a extremo sin mocks
│
├── main.py                      # Punto de entrada y coordinación general de la aplicación
├── maze.py                      # Generación del laberinto (Recursive Backtracking) y entorno
├── agent.py                     # Implementación del agente y algoritmo Q-Learning
├── training.py                  # Bucle de episodios, evaluación greedy y criterios de parada
├── visualization.py             # Interfaz gráfica con Pygame y panel de estadísticas
│
├── pyproject.toml               # Configuración del proyecto y dependencias aprobadas
├── uv.lock                      # Versiones exactas bloqueadas para reproducibilidad
├── .python-version              # Versión de Python fijada para el entorno (3.13.7)
├── .gitignore                   # Archivos y carpetas excluidos del repositorio
├── AGENTS.md                    # Reglas e instrucciones para agentes de programación IA
├── LICENSE                      # Licencia del proyecto (MIT)
└── README.md                    # Documentación general del proyecto
```

## 10. Bitácora de uso de herramientas de IA

Durante el desarrollo se mantendrá un registro de la utilización de las herramientas de Inteligencia Artificial.

Este documento tiene como finalidad registrar las tareas delegadas a las herramientas de IA, los resultados obtenidos, los errores detectados, las correcciones aplicadas y las decisiones técnicas tomadas durante el desarrollo del proyecto.

El registro detallado de las entradas se encuentra en el archivo [BITACORA.md](/docs/BITACORA.md), complementado con la trazabilidad técnica en [REGISTROS.md](/docs/REGISTROS.md).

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

La demostración visual puede ejecutarse directamente en local con `uv run python main.py`, mostrando el laberinto 10 × 10, los botones de control, el recorrido aprendido en azul claro y el panel lateral de estadísticas. *(Si se desea incluir material gráfico estático en la entrega, pueden añadirse capturas o un enlace a vídeo en este apartado).*

## 12. Evaluación y conclusiones

- **Calidad y funcionamiento de la demo:** Se ha construido una aplicación funcional, clara y modular, con separación de responsabilidades entre generación del laberinto (`maze.py`), agente (`agent.py`), entrenamiento (`training.py`), interfaz gráfica (`visualization.py`) y punto de entrada (`main.py`). La estabilidad del código está respaldada por 147 pruebas automatizadas con `unittest` (unitarias, de estrés y de integración extremo a extremo).
- **Resultados del algoritmo de aprendizaje seleccionado:** El algoritmo Q-Learning con estrategia ε-greedy y el sistema de recompensas definido (+100 meta, -5 pared, -1 movimiento válido) permite que el agente aprenda rutas válidas y cortas en laberintos aleatorios de 10 × 10 de forma rápida. Como limitación inherente a los parámetros fijos, en determinados laberintos o semillas el agente puede no alcanzar el criterio de parada temprana de 100 éxitos consecutivos antes de agotar los 2.000 episodios máximos.
- **Utilidad real de las herramientas de IA:** La combinación de herramientas resultó complementaria a lo largo del ciclo de vida: ChatGPT facilitó la investigación inicial y resolución de dudas; OpenCode permitió desarrollar de forma incremental los módulos del proyecto siguiendo `AGENTS.md`; y Antigravity con Gemini agilizó la ampliación de la batería de pruebas y la finalización de la documentación.
- **Ventajas y limitaciones observadas:** Las principales ventajas han sido la velocidad de implementación, la generación sistemática de casos de prueba y la coherencia estructural del código. Entre las limitaciones se han detectado desajustes iniciales de entorno (como la versión de Python en `.venv`), errores en firmas de *mocks* al integrar módulos y casos límite en tests que requirieron ajuste manual o iteración guiada.
- **Riesgos relacionados con privacidad, seguridad y mantenibilidad:** El uso de agentes que modifican archivos y ejecutan comandos exige supervisar permisos, controlar la información compartida con proveedores externos y evitar que la IA introduzca dependencias o refactorizaciones no solicitadas que dificulten el mantenimiento.
- **Importancia de la supervisión y el criterio humano durante el desarrollo:** Establecer reglas explícitas en `AGENTS.md`, trabajar por fases aprobadas, revisar cada cambio y validar el resultado con pruebas reales ha sido determinante para mantener el control del diseño y garantizar la fiabilidad de la demo final.

---

**Estado del proyecto:** Finalizado (aplicación funcional, batería de 147 pruebas automatizadas y documentación completada).

**Autores:** David Romero y Endika Perez.

**Fecha de inicio:** 07/12/2026
**Fecha de fin:** 16/12/2026
