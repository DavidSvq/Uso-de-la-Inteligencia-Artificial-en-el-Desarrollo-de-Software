"""Implementación del agente de aprendizaje por refuerzo (Q-Learning).

Este módulo define el agente que aprende a resolver el laberinto usando
Q-Learning. El agente mantiene una tabla Q y delega en el entorno (Maze)
la validación de movimientos y los límites del laberinto.

Parámetros y recompensas tomados de la documentación aprobada en AGENTS.md.
"""

import numpy as np

from maze import (
    ROWS,
    COLS,
    UP,
    DOWN,
    LEFT,
    RIGHT,
    ACTION_NAMES,
    ACTION_DELTAS,
)

# Acciones disponibles (coherentes con maze.py / AGENTS.md)
ACTIONS = (UP, DOWN, LEFT, RIGHT)
NUM_ACTIONS = len(ACTIONS)

# Parámetros de aprendizaje aprobados (AGENTS.md, sección 5.4)
DEFAULT_ALPHA = 0.1
DEFAULT_GAMMA = 0.9
DEFAULT_EPSILON = 1.0
DEFAULT_EPSILON_MIN = 0.01
DEFAULT_EPSILON_DECAY = 0.995

# Sistema de recompensas aprobado (AGENTS.md, sección 5.3)
REWARD_GOAL = 100
REWARD_WALL = -5
REWARD_MOVE = -1


class QLearningAgent:
    """Agente de Q-Learning para el entorno Maze.

    La tabla Q tiene dimensiones (rows, cols, num_actions) y almacena el
    valor estimado de ejecutar cada acción en cada celda del laberinto.

    Estado: tupla (fila, columna), coherente con maze.py.
    Acción: entero 0-3 (UP, DOWN, LEFT, RIGHT), coherente con maze.py.
    """

    def __init__(
        self,
        rows=ROWS,
        cols=COLS,
        alpha=DEFAULT_ALPHA,
        gamma=DEFAULT_GAMMA,
        epsilon=DEFAULT_EPSILON,
        epsilon_min=DEFAULT_EPSILON_MIN,
        epsilon_decay=DEFAULT_EPSILON_DECAY,
        seed=None,
    ):
        """Inicializa el agente y su tabla Q.

        Args:
            rows: Número de filas del entorno.
            cols: Número de columnas del entorno.
            alpha: Tasa de aprendizaje (α).
            gamma: Factor de descuento (γ).
            epsilon: Probabilidad inicial de exploración (ε).
            epsilon_min: Valor mínimo de ε.
            epsilon_decay: Factor multiplicativo de decaimiento de ε.
            seed: Semilla opcional para el generador aleatorio del agente.
        """
        self.rows = rows
        self.cols = cols
        self.alpha = alpha
        self.gamma = gamma
        self.epsilon = epsilon
        self.epsilon_min = epsilon_min
        self.epsilon_decay = epsilon_decay
        self._rng = np.random.default_rng(seed)

        # Tabla Q: una fila por celda de la cuadrícula y una columna por acción.
        # Se inicializa a 0.0 (sin conocimiento previo).
        self.q_table = np.zeros((self.rows, self.cols, NUM_ACTIONS), dtype=np.float64)

    def get_q_value(self, state, action):
        """Devuelve el valor Q para un estado y una acción."""
        row, col = state
        self._validate_state(state)
        self._validate_action(action)
        return float(self.q_table[row, col, action])

    def get_q_values(self, state):
        """Devuelve una copia de los valores Q de todas las acciones para un estado."""
        self._validate_state(state)
        row, col = state
        return self.q_table[row, col].copy()

    def set_q_value(self, state, action, value):
        """Establece el valor Q para un estado y una acción (útil para pruebas)."""
        row, col = state
        self._validate_state(state)
        self._validate_action(action)
        self.q_table[row, col, action] = value

    def select_action(self, state, maze, greedy_only=False):
        """Selecciona una acción usando la estrategia ε-greedy.

        Consulta los movimientos válidos al entorno (maze) para respetar las
        restricciones de movimiento y no duplicar la lógica de paredes.

        Args:
            state: Estado actual (fila, columna).
            maze: Instancia de Maze que representa el entorno.
            greedy_only: Si es True, desactiva la exploración (solo explotación).

        Returns:
            int: Acción seleccionada (UP, DOWN, LEFT, RIGHT).
        """
        self._validate_state(state)
        valid_actions = maze.get_valid_actions(state)

        if not valid_actions:
            raise ValueError(f"No hay acciones válidas desde el estado {state}.")

        # Exploración: acción aleatoria entre las acciones válidas.
        if not greedy_only and self._rng.random() < self.epsilon:
            return int(self._rng.choice(valid_actions))

        # Explotación: acción con mayor valor Q entre las acciones válidas.
        return self.best_action(state, valid_actions)

    def best_action(self, state, valid_actions):
        """Devuelve la acción válida con mayor valor Q.

        Si hay empate, elige aleatoriamente entre las acciones empatadas para
        evitar sesgo fijo hacia una dirección.

        Args:
            state: Estado actual (fila, columna).
            valid_actions: Lista de acciones válidas.

        Returns:
            int: Acción con mayor valor Q.
        """
        self._validate_state(state)
        if not valid_actions:
            raise ValueError("La lista de acciones válidas no puede estar vacía.")

        row, col = state
        q_values = self.q_table[row, col, valid_actions]
        max_q = np.max(q_values)
        # Índices (dentro de valid_actions) con el valor máximo.
        best_indices = np.flatnonzero(q_values == max_q)
        chosen_index = int(self._rng.choice(best_indices))
        return int(valid_actions[chosen_index])

    def calculate_reward(self, moved, hit_wall, reached_goal):
        """Calcula la recompensa según el resultado de la transición.

        Los valores provienen de AGENTS.md (sección 5.3):
            - Alcanzar la meta: +100
            - Intentar atravesar una pared: -5
            - Realizar un movimiento válido: -1

        Args:
            moved: True si el agente cambió de celda.
            hit_wall: True si chocó contra pared/límite.
            reached_goal: True si alcanzó la meta.

        Returns:
            int: Recompensa correspondiente.
        """
        if reached_goal:
            return REWARD_GOAL
        if hit_wall:
            return REWARD_WALL
        if moved:
            return REWARD_MOVE
        # Caso defensivo: transición sin movimiento ni muro ni meta.
        return REWARD_WALL

    def update_q(self, state, action, reward, next_state, done):
        """Actualiza la tabla Q usando la regla de Q-Learning.

        Fórmula:
            Q(s,a) = Q(s,a) + α [r + γ max_a' Q(s',a') - Q(s,a)]

        Si `done` es True (estado terminal, p. ej. meta alcanzada), no se
        incorpora el valor futuro: el objetivo es solo la recompensa inmediata.

        Args:
            state: Estado actual (fila, columna).
            action: Acción realizada.
            reward: Recompensa obtenida.
            next_state: Estado resultante (fila, columna).
            done: True si la transición llega a un estado terminal.

        Returns:
            float: Nuevo valor Q actualizado para (state, action).
        """
        self._validate_state(state)
        self._validate_state(next_state)
        self._validate_action(action)

        row, col = state
        next_row, next_col = next_state

        current_q = self.q_table[row, col, action]
        future_q = 0.0 if done else float(np.max(self.q_table[next_row, next_col]))

        new_q = current_q + self.alpha * (reward + self.gamma * future_q - current_q)
        self.q_table[row, col, action] = new_q
        return float(new_q)

    def decay_epsilon(self):
        """Reduce epsilon según el factor de decaimiento, respetando el mínimo."""
        self.epsilon = max(self.epsilon_min, self.epsilon * self.epsilon_decay)
        return self.epsilon

    def reset_q_table(self):
        """Reinicia la tabla Q a ceros (sin conocimiento previo)."""
        self.q_table.fill(0.0)

    def _validate_state(self, state):
        """Valida que un estado sea una coordenada dentro del entorno."""
        if not (isinstance(state, tuple) and len(state) == 2):
            raise ValueError(f"El estado debe ser una tupla (fila, columna): {state}")
        row, col = state
        if not (0 <= row < self.rows and 0 <= col < self.cols):
            raise ValueError(f"Estado fuera de rango: {state}")

    def _validate_action(self, action):
        """Valida que una acción sea una de las 4 acciones permitidas."""
        if action not in ACTIONS:
            raise ValueError(
                f"Acción no válida: {action}. Acciones permitidas: {ACTIONS}"
            )
