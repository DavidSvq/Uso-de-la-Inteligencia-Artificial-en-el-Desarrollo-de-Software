"""Gestión del entorno del laberinto en el proyecto Maze RL.

Este módulo define la estructura del laberinto, su generación aleatoria
(Recursive Backtracking) y las operaciones de consulta/movimiento que el
agente necesitará en fases posteriores.

Representación:
    - Posición: tupla (fila, columna), con índices base 0.
      (0, 0) es la esquina superior izquierda.
    - Movimiento/acción: entero de 0 a 3 (ver constantes UP, DOWN, LEFT, RIGHT).
    - Cuadrícula (grid): matriz NumPy de forma (ROWS, COLS) con valores
      PATH (0) para celdas transitables y WALL (1) para muros.
"""

from collections import deque
import random

import numpy as np

# Dimensiones fijas del laberinto (definidas en AGENTS.md)
ROWS = 10
COLS = 10

# Valores de celda
PATH = 0
WALL = 1

# Acciones disponibles (alineadas con AGENTS.md: 0=Arriba, 1=Abajo, 2=Izquierda, 3=Derecha)
UP = 0
DOWN = 1
LEFT = 2
RIGHT = 3

ACTION_NAMES = {
    UP: "up",
    DOWN: "down",
    LEFT: "left",
    RIGHT: "right",
}

# Desplazamiento (delta_fila, delta_columna) asociado a cada acción.
ACTION_DELTAS = {
    UP: (-1, 0),
    DOWN: (1, 0),
    LEFT: (0, -1),
    RIGHT: (0, 1),
}


class Maze:
    """Representa un laberinto de tamaño fijo generado aleatoriamente.

    El laberinto se modela como una cuadrícula de ROWS x COLS celdas.
    Cada celda es transitable (PATH) o un muro (WALL).

    Atributos principales:
        rows (int): Número de filas.
        cols (int): Número de columnas.
        grid (numpy.ndarray): Cuadrícula del laberinto.
        start (tuple[int, int]): Posición inicial del agente (fila, columna).
        goal (tuple[int, int]): Posición de la meta (fila, columna).
    """

    def __init__(self, rows=ROWS, cols=COLS, seed=None):
        """Inicializa el laberinto.

        Args:
            rows: Número de filas de la cuadrícula.
            cols: Número de columnas de la cuadrícula.
            seed: Semilla opcional para el generador aleatorio. Útil para
                reproducir laberintos durante pruebas.

        Raises:
            ValueError: Si las dimensiones no coinciden con las establecidas
                en la configuración del proyecto.
        """
        if rows != ROWS or cols != COLS:
            raise ValueError(
                f"Las dimensiones deben ser {ROWS}x{COLS} (configuración fija del proyecto)."
            )

        self.rows = rows
        self.cols = cols
        self._rng = random.Random(seed)
        # Se inicia todo como muro; el algoritmo de generación tallará los caminos.
        self.grid = np.full((self.rows, self.cols), WALL, dtype=np.int8)

        # Posiciones por defecto (se recalculan/validan al generar).
        self.start = (0, 0)
        self.goal = self._default_goal()

    def _default_goal(self):
        """Calcula una posición de meta por defecto garantizando que sea tallable.

        El algoritmo de tallado avanza de 2 en 2 desde (0, 0), por lo que las
        celdas "nodo" quedan en coordenadas pares. Para tamaños pares (como
        10x10) la última coordenada par dentro de la cuadrícula es rows-2/cols-2.
        Para tamaños impares sería rows-1/cols-1.

        Returns:
            tuple[int, int]: Coordenada (fila, columna) de la meta por defecto.
        """
        goal_row = self.rows - 1 if self.rows % 2 == 1 else self.rows - 2
        goal_col = self.cols - 1 if self.cols % 2 == 1 else self.cols - 2
        return (max(0, goal_row), max(0, goal_col))

    def generate(self):
        """Genera el laberinto usando Recursive Backtracking.

        El algoritmo parte de una cuadrícula llena de muros, marca una celda
        inicial como camino y va tallando pasillos avanzando de dos en dos
        celdas. Al moverse a una celda vecina no visitada, derriba el muro
        intermedio. Cuando no hay vecinos disponibles, retrocede (backtracking)
        hasta encontrar una celda con vecinos sin visitar.

        Tras la generación se asignan la posición inicial y la meta, y se
        comprueba que el laberinto resultante es válido.

        Returns:
            numpy.ndarray: La cuadrícula generada (self.grid).

        Raises:
            RuntimeError: Si el laberinto generado no supera la validación.
        """
        self.grid.fill(WALL)

        # La celda de inicio del tallado coincide con la posición inicial.
        start_row, start_col = self.start
        self.grid[start_row, start_col] = PATH

        # Pila explícita para el backtracking (evita depender del límite de
        # recursión de Python y deja el flujo del algoritmo muy claro).
        stack = [(start_row, start_col)]

        while stack:
            current_row, current_col = stack[-1]
            neighbors = self._unvisited_neighbors(current_row, current_col)

            if neighbors:
                # Elegimos un vecino no visitado al azar.
                next_row, next_col = self._rng.choice(neighbors)

                # Derribamos el muro intermedio entre la celda actual y la vecina.
                wall_row = current_row + (next_row - current_row) // 2
                wall_col = current_col + (next_col - current_col) // 2
                self.grid[wall_row, wall_col] = PATH

                # Marcamos la celda vecina como camino y avanzamos.
                self.grid[next_row, next_col] = PATH
                stack.append((next_row, next_col))
            else:
                # No hay vecinos sin visitar: retrocedemos.
                stack.pop()

        # Aseguramos que la meta esté dentro de la cuadrícula y sea transitable.
        self.goal = self._default_goal()
        self._ensure_position_is_path(self.goal)

        self._validate_generated_maze()
        return self.grid

    def _ensure_position_is_path(self, position):
        """Garantiza que una posición sea transitable, abriendo conexión si hace falta.

        Esta protección cubre el caso de metas en coordenadas no "nodo" (por
        ejemplo, tamaños pares). Si la posición ya es camino, no hace nada.
        Si es muro, la convierte en camino y la conecta con un vecino transitable
        adyacente; si no existe, excava hacia una celda camino conocida.

        Args:
            position: Coordenada (fila, columna) a garantizar como camino.
        """
        row, col = position
        if not self._is_inside(row, col):
            raise ValueError(f"La posición {position} está fuera del laberinto.")

        if self.grid[row, col] == PATH:
            return

        self.grid[row, col] = PATH

        # Intentamos conectar con un vecino ortogonal que ya sea camino.
        path_neighbors = [
            (row + dr, col + dc)
            for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1))
            if self._is_inside(row + dr, col + dc)
            and self.grid[row + dr, col + dc] == PATH
        ]
        if path_neighbors:
            return

        # Si no hay vecino camino (caso raro en tamaños pequeños), abrimos un
        # paso hacia la celda camino más cercana en dirección Manhattan simple.
        for dr, dc in ((-1, 0), (0, -1), (1, 0), (0, 1)):
            nr, nc = row + dr, col + dc
            while self._is_inside(nr, nc):
                if self.grid[nr, nc] == PATH:
                    # Abrimos el corredor desde (nr,nc) hasta position.
                    cr, cc = nr, nc
                    while (cr, cc) != (row, col):
                        if cr < row:
                            cr += 1
                        elif cr > row:
                            cr -= 1
                        elif cc < col:
                            cc += 1
                        elif cc > col:
                            cc -= 1
                        self.grid[cr, cc] = PATH
                    return
                nr += dr
                nc += dc

    def _unvisited_neighbors(self, row, col):
        """Devuelve los vecinos a distancia 2 que siguen siendo muro.

        Se usa distancia 2 para conservar un muro de separación entre pasillos,
        que es la base del patrón de Recursive Backtracking sobre cuadrícula.

        Args:
            row: Fila de la celda actual.
            col: Columna de la celda actual.

        Returns:
            list[tuple[int, int]]: Lista de coordenadas (fila, columna) vecinas.
        """
        neighbors = []
        # Desplazamientos: arriba, abajo, izquierda, derecha (2 celdas).
        directions = [(-2, 0), (2, 0), (0, -2), (0, 2)]

        for dr, dc in directions:
            new_row = row + dr
            new_col = col + dc
            if self._is_inside(new_row, new_col) and self.grid[new_row, new_col] == WALL:
                neighbors.append((new_row, new_col))

        return neighbors

    def _is_inside(self, row, col):
        """Comprueba si una coordenada está dentro de los límites del laberinto."""
        return 0 <= row < self.rows and 0 <= col < self.cols

    def in_bounds(self, position):
        """Indica si una posición (fila, columna) está dentro del laberinto."""
        row, col = position
        return self._is_inside(row, col)

    def is_path(self, row, col):
        """Indica si una celda es transitable."""
        return self._is_inside(row, col) and self.grid[row, col] == PATH

    def is_wall(self, row, col):
        """Indica si una celda es un muro."""
        return self._is_inside(row, col) and self.grid[row, col] == WALL

    def is_walkable(self, position):
        """Indica si una posición es transitable y está dentro de límites.

        Args:
            position: Coordenada (fila, columna).

        Returns:
            bool: True si la posición se puede pisar.
        """
        row, col = position
        return self.is_path(row, col)

    def get_valid_actions(self, position):
        """Devuelve las acciones válidas desde una posición dada.

        Una acción es válida si el destino está dentro del laberinto y no es
        un muro.

        Args:
            position: Coordenada actual (fila, columna).

        Returns:
            list[int]: Lista de acciones válidas (UP, DOWN, LEFT, RIGHT).

        Raises:
            ValueError: Si la posición origen está fuera de límites o es un muro.
        """
        if not self.in_bounds(position):
            raise ValueError(f"La posición {position} está fuera del laberinto.")
        if not self.is_walkable(position):
            raise ValueError(f"La posición {position} no es transitable.")

        row, col = position
        valid_actions = []
        for action, (dr, dc) in ACTION_DELTAS.items():
            destination = (row + dr, col + dc)
            if self.is_walkable(destination):
                valid_actions.append(action)
        return valid_actions

    def get_valid_moves(self, position):
        """Devuelve los destinos válidos desde una posición dada.

        Es una vista complementaria a `get_valid_actions()` que devuelve las
        coordenadas destino en lugar de los identificadores de acción.

        Args:
            position: Coordenada actual (fila, columna).

        Returns:
            list[tuple[int, int]]: Lista de posiciones destino alcanzables.
        """
        row, col = position
        return [
            (row + ACTION_DELTAS[action][0], col + ACTION_DELTAS[action][1])
            for action in self.get_valid_actions(position)
        ]

    def can_move(self, position, action):
        """Indica si una acción desde una posición es válida.

        Args:
            position: Coordenada actual (fila, columna).
            action: Acción a evaluar (UP, DOWN, LEFT, RIGHT).

        Returns:
            bool: True si el movimiento es posible.
        """
        if action not in ACTION_DELTAS:
            return False
        if not self.in_bounds(position) or not self.is_walkable(position):
            return False
        row, col = position
        dr, dc = ACTION_DELTAS[action]
        return self.is_walkable((row + dr, col + dc))

    def move(self, position, action):
        """Calcula el resultado de intentar una acción desde una posición.

        No modifica el estado interno del laberinto: el laberinto es el
        entorno y la posición del agente la gestionará la lógica del agente.

        Reglas:
            - Si la acción es válida, devuelve la nueva posición.
            - Si choca contra un muro o sale de límites, devuelve la misma
              posición (el movimiento se rechaza).
            - Si la acción no es reconocida, lanza ValueError.

        Args:
            position: Coordenada actual (fila, columna).
            action: Acción a realizar (UP, DOWN, LEFT, RIGHT).

        Returns:
            tuple[int, int]: Posición resultante tras el intento de movimiento.

        Raises:
            ValueError: Si la acción no es válida o la posición origen no es
                transitable.
        """
        if action not in ACTION_DELTAS:
            raise ValueError(f"Acción no reconocida: {action}. Use UP(0), DOWN(1), LEFT(2), RIGHT(3).")
        if not self.in_bounds(position):
            raise ValueError(f"La posición {position} está fuera del laberinto.")
        if not self.is_walkable(position):
            raise ValueError(f"La posición origen {position} no es transitable.")

        row, col = position
        dr, dc = ACTION_DELTAS[action]
        destination = (row + dr, col + dc)

        if self.is_walkable(destination):
            return destination
        return position

    def step(self, position, action):
        """Aplica un movimiento y devuelve información útil para el entrenamiento.

        Este método es un envoltorio cómodo sobre `move()` pensado para la
        futura integración con Q-Learning, sin implementar Q-Learning aquí.

        Args:
            position: Coordenada actual (fila, columna).
            action: Acción a realizar.

        Returns:
            dict: Diccionario con:
                - position: posición resultante.
                - moved: si el agente cambió de celda.
                - hit_wall: si el intento chocó con muro o límite.
                - reached_goal: si la posición resultante es la meta.
        """
        new_position = self.move(position, action)
        moved = new_position != position
        return {
            "position": new_position,
            "moved": moved,
            "hit_wall": not moved,
            "reached_goal": new_position == self.goal,
        }

    def has_path(self, start=None, goal=None):
        """Comprueba si existe un camino transitable entre inicio y meta.

        Usa una búsqueda en anchura (BFS), adecuada para verificar conectividad
        en una cuadrícula no ponderada.

        Args:
            start: Posición de inicio. Por defecto, self.start.
            goal: Posición objetivo. Por defecto, self.goal.

        Returns:
            bool: True si existe un camino válido entre start y goal.
        """
        start = self.start if start is None else start
        goal = self.goal if goal is None else goal

        if not self.is_walkable(start) or not self.is_walkable(goal):
            return False
        if start == goal:
            return True

        visited = np.zeros((self.rows, self.cols), dtype=bool)
        queue = deque([start])
        visited[start[0], start[1]] = True

        while queue:
            row, col = queue.popleft()
            for dr, dc in ACTION_DELTAS.values():
                nr, nc = row + dr, col + dc
                if not self._is_inside(nr, nc) or visited[nr, nc]:
                    continue
                if self.grid[nr, nc] != PATH:
                    continue
                if (nr, nc) == goal:
                    return True
                visited[nr, nc] = True
                queue.append((nr, nc))

        return False

    def validate(self):
        """Valida que el laberinto cumple las condiciones de la Fase 3.

        Returns:
            dict: Resultado de validación con la clave 'ok' y detalles.

        Raises:
            ValueError: Si se detecta una condición inválida.
        """
        if self.grid.shape != (self.rows, self.cols):
            raise ValueError(
                f"Dimensiones incorrectas: {self.grid.shape}, se esperaba {(self.rows, self.cols)}."
            )

        unique_values = set(np.unique(self.grid).tolist())
        if not unique_values.issubset({PATH, WALL}):
            raise ValueError(f"La cuadrícula contiene valores inválidos: {unique_values}.")

        if not self.in_bounds(self.start):
            raise ValueError(f"La posición inicial {self.start} está fuera de límites.")
        if not self.in_bounds(self.goal):
            raise ValueError(f"La meta {self.goal} está fuera de límites.")

        if not self.is_walkable(self.start):
            raise ValueError(f"La posición inicial {self.start} no es transitable.")
        if not self.is_walkable(self.goal):
            raise ValueError(f"La meta {self.goal} no es transitable.")

        if not self.has_path(self.start, self.goal):
            raise ValueError("No existe un camino válido entre la posición inicial y la meta.")

        return {
            "ok": True,
            "rows": self.rows,
            "cols": self.cols,
            "start": self.start,
            "goal": self.goal,
            "path_cells": int((self.grid == PATH).sum()),
            "wall_cells": int((self.grid == WALL).sum()),
        }

    def _validate_generated_maze(self):
        """Valida el laberinto recién generado y lanza error si es inválido."""
        self.validate()

    def to_ascii(self, show_start_goal=True):
        """Devuelve una representación textual del laberinto para depuración.

        Args:
            show_start_goal: Si es True, marca inicio ('S') y meta ('G').

        Returns:
            str: Dibujo ASCII del laberinto.
        """
        lines = []
        border = "+" + "-" * self.cols + "+"
        lines.append(border)
        for row in range(self.rows):
            row_chars = []
            for col in range(self.cols):
                position = (row, col)
                if show_start_goal and position == self.start:
                    row_chars.append("S")
                elif show_start_goal and position == self.goal:
                    row_chars.append("G")
                elif self.grid[row, col] == PATH:
                    row_chars.append(" ")
                else:
                    row_chars.append("#")
            lines.append("|" + "".join(row_chars) + "|")
        lines.append(border)
        return "\n".join(lines)
