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