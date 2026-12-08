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