"""Representación gráfica de la aplicación Maze RL mediante Pygame (Fase 6).

Responsabilidades de este módulo:
- Crear y gestionar la ventana principal y los eventos de Pygame.
- Dibujar el laberinto, el agente, el recorrido aprendido y las estadísticas.
- Coordinar la ejecución del entrenamiento sin bloquear el bucle principal.

La generación del laberinto, el aprendizaje y el entrenamiento permanecen en
``maze.py``, ``agent.py`` y ``training.py``. Este módulo no reimplementa esas
funciones: consume sus interfaces públicas.
"""

from __future__ import annotations

import queue
import threading

import pygame

from agent import QLearningAgent
from maze import COLS, ROWS, Maze
from training import MAX_MOVES_PER_EPISODE, train

# ---------------------------------------------------------------------------
# Configuración de la ventana y del trazado
# ---------------------------------------------------------------------------

WINDOW_TITLE = "Maze RL - Reinforcement Learning Demo"
WINDOW_WIDTH = 900
WINDOW_HEIGHT = 620
FPS = 60

CELL_SIZE = 48
MAZE_ORIGIN = (24, 72)
MAZE_WIDTH = CELL_SIZE * COLS
MAZE_HEIGHT = CELL_SIZE * ROWS

SIDEBAR_X = MAZE_ORIGIN[0] + MAZE_WIDTH + 28
SIDEBAR_TOP = MAZE_ORIGIN[1]
SIDEBAR_WIDTH = WINDOW_WIDTH - SIDEBAR_X - 24
SIDEBAR_HEIGHT = MAZE_HEIGHT

# ---------------------------------------------------------------------------
# Colores aprobados en AGENTS.md (paredes, caminos, inicio, meta, agente y
# recorrido aprendido) y colores auxiliares de la interfaz.
# ---------------------------------------------------------------------------

COLOR_BACKGROUND = (242, 244, 247)
COLOR_WALL = (0, 0, 0)
COLOR_PATH = (255, 255, 255)
COLOR_START = (46, 101, 214)
COLOR_GOAL = (46, 160, 67)
COLOR_AGENT = (255, 213, 0)
COLOR_LEARNED_PATH = (168, 216, 238)

COLOR_GRID = (195, 200, 208)
COLOR_TEXT = (28, 30, 34)
COLOR_MUTED = (95, 100, 110)
COLOR_PANEL = (255, 255, 255)
COLOR_PANEL_BORDER = (188, 194, 204)
COLOR_SEPARATOR = (220, 224, 230)
COLOR_ERROR = (180, 35, 35)

COLOR_BUTTON = (45, 110, 220)
COLOR_BUTTON_HOVER = (66, 132, 242)
COLOR_BUTTON_DISABLED = (196, 200, 208)
COLOR_BUTTON_TEXT = (255, 255, 255)
COLOR_BUTTON_TEXT_DISABLED = (110, 115, 124)

STATUS_LABELS = {
    "pending": "Pendiente",
    "running": "En curso",
    "finished": "Finalizado",
    "solved": "Resuelto",
}

STATUS_COLORS = {
    "pending": COLOR_MUTED,
    "running": (190, 110, 0),
    "finished": COLOR_BUTTON,
    "solved": COLOR_GOAL,
}


# ---------------------------------------------------------------------------
# Funciones de apoyo (sin estado de Pygame, verificables de forma automática)
# ---------------------------------------------------------------------------


def cell_rect(row, col):
    """Devuelve el rectángulo de pantalla de la celda ``(row, col)``."""
    return pygame.Rect(
        MAZE_ORIGIN[0] + col * CELL_SIZE,
        MAZE_ORIGIN[1] + row * CELL_SIZE,
        CELL_SIZE,
        CELL_SIZE,
    )


def get_cell_base_color(row, col, maze, learned_path_cells=frozenset()):
    """Devuelve el color base de una celda antes de superponer el agente.

    El orden de prioridad garantiza que paredes, inicio y meta mantengan su
    identidad incluso si el recorrido aprendido pasa por ellas.
    """
    if maze.is_wall(row, col):
        return COLOR_WALL
    if (row, col) == maze.start:
        return COLOR_START
    if (row, col) == maze.goal:
        return COLOR_GOAL
    if (row, col) in learned_path_cells:
        return COLOR_LEARNED_PATH
    return COLOR_PATH


def build_greedy_path(agent, maze, max_moves=MAX_MOVES_PER_EPISODE):
    """Reconstruye el recorrido del agente usando solo explotación.

    No actualiza la tabla Q ni modifica epsilon: únicamente consulta la
    política aprendida y simula los movimientos sobre el laberinto.

    Args:
        agent: Instancia de ``QLearningAgent`` ya entrenada.
        maze: Instancia de ``Maze`` sobre la que se simula el recorrido.
        max_moves: Número máximo de acciones a simular.

    Returns:
        dict: ``success``, ``path``, ``moves``, ``total_reward`` y ``error``.
    """
    state = maze.start
    path = [state]
    total_reward = 0.0
    success = False
    error = None

    for _ in range(max_moves):
        try:
            action = agent.select_action(state, maze, greedy_only=True)
            step = maze.step(state, action)
        except ValueError as exc:
            error = str(exc)
            break

        total_reward += agent.calculate_reward(
            moved=step["moved"],
            hit_wall=step["hit_wall"],
            reached_goal=step["reached_goal"],
        )
        state = step["position"]
        path.append(state)

        if step["reached_goal"]:
            success = True
            break

    return {
        "success": success,
        "path": path,
        "moves": len(path) - 1,
        "total_reward": float(total_reward),
        "error": error,
    }


def build_statistics_view(
    training_result,
    status,
    learned_path_success=None,
    learned_path_moves=None,
    error=None,
):
    """Prepara los textos de estadísticas a partir del resultado de training.py.

    No recalcula el entrenamiento: lee las claves ya recopiladas por
    ``training.train()`` y las presenta para la interfaz.
    """
    view = {
        "status": STATUS_LABELS.get(status, status),
        "episodes": "—",
        "last_moves": "—",
        "reward": "—",
        "consecutive": "—",
        "epsilon": "—",
        "result": "",
        "path": "—",
    }

    if status == "running":
        view["result"] = (
            "Entrenamiento en curso. La ventana sigue respondiendo a los eventos."
        )
        view["path"] = "Recorrido: pendiente de finalizar el entrenamiento"
        return view

    if error:
        view["result"] = f"Error durante el entrenamiento: {error}"
        view["path"] = "Recorrido: no disponible"
        return view

    if training_result is None:
        view["result"] = "Pulsa 'Iniciar entrenamiento' para comenzar."
        return view

    view["episodes"] = str(training_result["episodes_executed"])
    episodes = training_result.get("episodes") or []
    if episodes:
        last_episode = episodes[-1]
        view["last_moves"] = str(last_episode["moves"])
        view["reward"] = f"{last_episode['total_reward']:.1f}"
    view["consecutive"] = str(training_result["consecutive_successes"])
    view["epsilon"] = f"{training_result['final_epsilon']:.3f}"

    if training_result["solved"]:
        if learned_path_success:
            view["result"] = (
                "El agente ha resuelto el laberinto durante 100 evaluaciones "
                "greedy consecutivas."
            )
        else:
            view["result"] = (
                "El entrenamiento alcanzó 100 éxitos greedy consecutivos, pero "
                "no se pudo reconstruir un recorrido válido."
            )
    elif learned_path_success:
        view["result"] = (
            "El agente ha encontrado un recorrido válido mediante explotación."
        )
    else:
        view["result"] = (
            "El agente no ha encontrado un recorrido válido mediante explotación."
        )

    if learned_path_success:
        view["path"] = f"Recorrido aprendido: {learned_path_moves} movimientos"
    else:
        view["path"] = "Recorrido aprendido: no disponible"

    return view


# ---------------------------------------------------------------------------
# Aplicación de Pygame
# ---------------------------------------------------------------------------


class MazeApp:
    """Ventana principal de la demo.

    Mantiene el estado de la interfaz (laberinto, agente, entrenamiento y
    recorrido aprendido) y separa la ejecución del entrenamiento en un hilo
    para que el bucle de Pygame no se bloquee.
    """

    def __init__(self, maze=None, agent=None):
        """Crea la ventana y prepara el primer laberinto.

        Args:
            maze: Laberinto ya generado (útil para pruebas). Si es ``None``,
                se crea y genera un laberinto nuevo.
            agent: Agente ya creado por la aplicación principal. Si es
                ``None``, se crea uno nuevo sin conocimiento previo.

        Raises:
            ValueError: Si el agente no tiene las dimensiones del laberinto.
        """
        if maze is None:
            maze = Maze()
            maze.generate()

        if agent is None:
            agent = QLearningAgent()
        elif agent.rows != maze.rows or agent.cols != maze.cols:
            raise ValueError(
                "El agente y el laberinto deben tener las mismas dimensiones: "
                f"agente {agent.rows}x{agent.cols}, laberinto {maze.rows}x{maze.cols}."
            )

        self.maze = maze
        self.agent = agent
        self.agent_position = self.maze.start

        self.training_result = None
        self.training_error = None
        self.status = "pending"
        self.learned_path = []
        self.learned_path_success = False
        self.learned_path_moves = 0

        self._training_thread = None
        self._training_queue = None

        pygame.init()
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption(WINDOW_TITLE)
        self.clock = pygame.time.Clock()

        self.title_font = pygame.font.Font(None, 32)
        self.title_font.set_bold(True)
        self.subtitle_font = pygame.font.Font(None, 19)
        self.button_font = pygame.font.Font(None, 22)
        self.button_font.set_bold(True)
        self.body_bold_font = pygame.font.Font(None, 19)
        self.body_bold_font.set_bold(True)
        self.small_font = pygame.font.Font(None, 17)
        self.heading_font = pygame.font.Font(None, 17)
        self.heading_font.set_bold(True)
        self.badge_font = pygame.font.Font(None, 15)
        self.badge_font.set_bold(True)

        panel_x = SIDEBAR_X + 16
        panel_width = SIDEBAR_WIDTH - 32
        self.panel_rect = pygame.Rect(
            SIDEBAR_X, SIDEBAR_TOP, SIDEBAR_WIDTH, SIDEBAR_HEIGHT
        )
        self.training_button_rect = pygame.Rect(
            panel_x, SIDEBAR_TOP + 16, panel_width, 46
        )
        self.new_maze_button_rect = pygame.Rect(
            panel_x, SIDEBAR_TOP + 72, panel_width, 46
        )

        self.running = True

    # -- Estado y acciones -------------------------------------------------

    def is_training(self):
        """Indica si hay un entrenamiento en ejecución o pendiente de recoger."""
        return self.status == "running"

    def start_training(self):
        """Inicia un entrenamiento nuevo en segundo plano si no hay otro activo."""
        if self.is_training():
            return

        self.training_result = None
        self.training_error = None
        self.learned_path = []
        self.learned_path_success = False
        self.learned_path_moves = 0
        agent = QLearningAgent()
        self.agent = agent
        self.agent_position = self.maze.start
        self.status = "running"

        training_queue = queue.Queue()
        self._training_queue = training_queue
        maze = self.maze

        def worker():
            try:
                # Se entrena el agente creado por la aplicación (tabla Q nueva).
                result = train(maze, agent=agent)
                training_queue.put((result, None))
            except Exception as exc:  # La interfaz no debe quedarse esperando.
                training_queue.put((None, exc))

        self._training_thread = threading.Thread(
            target=worker, name="maze-rl-training", daemon=True
        )
        self._training_thread.start()

    def poll_training(self):
        """Recoge el resultado del entrenamiento cuando el hilo termina."""
        if self.status != "running" or self._training_queue is None:
            return

        try:
            result, error = self._training_queue.get_nowait()
        except queue.Empty:
            return

        self._training_thread = None
        self._training_queue = None

        if error is not None:
            self.training_error = f"{type(error).__name__}: {error}"
            self.agent_position = self.maze.start
            self.status = "finished"
            return

        self.training_result = result
        self.agent = result["agent"]

        try:
            path_info = build_greedy_path(result["agent"], self.maze)
        except Exception as exc:  # Defensivo: evita romper el bucle gráfico.
            self.training_error = (
                f"Error al reconstruir el recorrido: {type(exc).__name__}: {exc}"
            )
            self.agent_position = self.maze.start
            self.status = "finished"
            return

        self.learned_path_success = path_info["success"]
        self.learned_path_moves = path_info["moves"]
        self.learned_path = path_info["path"] if path_info["success"] else []
        self.agent_position = (
            path_info["path"][-1] if path_info["success"] else self.maze.start
        )
        self.status = "solved" if result["solved"] else "finished"

    def new_maze(self):
        """Genera un laberinto nuevo y reinicia todo el estado de la demo."""
        if self.is_training():
            return

        maze = Maze()
        maze.generate()

        self.maze = maze
        self.agent = QLearningAgent()
        self.agent_position = self.maze.start
        self.training_result = None
        self.training_error = None
        self.status = "pending"
        self.learned_path = []
        self.learned_path_success = False
        self.learned_path_moves = 0

    def handle_events(self):
        """Procesa los eventos de Pygame (cierre, teclado y ratón)."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                self.running = False
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if self.training_button_rect.collidepoint(event.pos):
                    self.start_training()
                elif self.new_maze_button_rect.collidepoint(event.pos):
                    self.new_maze()

    def close(self):
        """Cierra Pygame de forma ordenada."""
        self.running = False
        pygame.quit()

    # -- Bucle principal ---------------------------------------------------

    def run(self):
        """Ejecuta el bucle principal de la aplicación."""
        try:
            while self.running:
                self.handle_events()
                self.poll_training()
                self.render()
                pygame.display.flip()
                self.clock.tick(FPS)
        finally:
            self.close()

    # -- Dibujo ------------------------------------------------------------

    def render(self):
        """Dibuja un fotograma completo en la superficie de la ventana."""
        self.screen.fill(COLOR_BACKGROUND)
        self._draw_header()
        self._draw_maze()
        self._draw_sidebar()

    def _draw_header(self):
        title = self.title_font.render(WINDOW_TITLE, True, COLOR_TEXT)
        self.screen.blit(title, (MAZE_ORIGIN[0], 20))
        subtitle = self.subtitle_font.render(
            "Aprendizaje por refuerzo (Q-Learning)", True, COLOR_MUTED
        )
        self.screen.blit(subtitle, (MAZE_ORIGIN[0], 48))

    def _draw_maze(self):
        learned_path_cells = set(self.learned_path)

        for row in range(self.maze.rows):
            for col in range(self.maze.cols):
                rect = cell_rect(row, col)
                color = get_cell_base_color(
                    row, col, self.maze, learned_path_cells
                )
                pygame.draw.rect(self.screen, color, rect)
                pygame.draw.rect(self.screen, COLOR_GRID, rect, 1)

        self._draw_position_label(self.maze.start, "I")
        if self.maze.goal != self.maze.start:
            self._draw_position_label(self.maze.goal, "M")

        if self.agent_position is not None:
            self._draw_agent(self.agent_position)

        maze_rect = pygame.Rect(
            MAZE_ORIGIN[0], MAZE_ORIGIN[1], MAZE_WIDTH, MAZE_HEIGHT
        )
        pygame.draw.rect(self.screen, COLOR_WALL, maze_rect, 3)

    def _draw_position_label(self, position, label):
        row, col = position
        surface = self.small_font.render(label, True, (255, 255, 255))
        rect = surface.get_rect(center=cell_rect(row, col).center)
        self.screen.blit(surface, rect)

    def _draw_agent(self, position):
        row, col = position
        rect = cell_rect(row, col)
        agent_rect = rect.inflate(-8, -8)
        pygame.draw.rect(self.screen, COLOR_AGENT, agent_rect, border_radius=4)
        pygame.draw.rect(
            self.screen, COLOR_WALL, agent_rect, 2, border_radius=4
        )

        # Si el agente coincide con inicio o meta, se deja visible un borde del
        # color original y una insignia para no perder la referencia.
        if position == self.maze.start:
            self._draw_badge(rect, "I", COLOR_START)
        elif position == self.maze.goal:
            self._draw_badge(rect, "M", COLOR_GOAL)

    def _draw_badge(self, cell, label, color):
        badge = pygame.Rect(cell.left + 3, cell.top + 3, 18, 18)
        pygame.draw.rect(self.screen, color, badge, border_radius=3)
        pygame.draw.rect(
            self.screen, (255, 255, 255), badge, 1, border_radius=3
        )
        surface = self.badge_font.render(label, True, (255, 255, 255))
        rect = surface.get_rect(center=badge.center)
        self.screen.blit(surface, rect)

    def _draw_sidebar(self):
        pygame.draw.rect(
            self.screen, COLOR_PANEL, self.panel_rect, border_radius=10
        )
        pygame.draw.rect(
            self.screen,
            COLOR_PANEL_BORDER,
            self.panel_rect,
            2,
            border_radius=10,
        )

        training_label = (
            "Entrenando..." if self.is_training() else "Iniciar entrenamiento"
        )
        self._draw_button(
            self.training_button_rect,
            training_label,
            enabled=not self.is_training(),
        )
        self._draw_button(
            self.new_maze_button_rect,
            "Nuevo laberinto",
            enabled=not self.is_training(),
        )

        inner_x = SIDEBAR_X + 16
        inner_right = SIDEBAR_X + SIDEBAR_WIDTH - 16
        inner_width = inner_right - inner_x

        separator_y = SIDEBAR_TOP + 134
        pygame.draw.line(
            self.screen,
            COLOR_SEPARATOR,
            (inner_x, separator_y),
            (inner_right, separator_y),
            1,
        )

        heading = self.heading_font.render("ESTADÍSTICAS", True, COLOR_MUTED)
        self.screen.blit(heading, (inner_x, SIDEBAR_TOP + 146))

        view = build_statistics_view(
            self.training_result,
            self.status,
            learned_path_success=self.learned_path_success,
            learned_path_moves=self.learned_path_moves,
            error=self.training_error,
        )

        status_color = STATUS_COLORS.get(self.status, COLOR_TEXT)
        status_surface = self.body_bold_font.render(
            f"Estado: {view['status']}", True, status_color
        )
        self.screen.blit(status_surface, (inner_x, SIDEBAR_TOP + 170))

        stat_rows = (
            ("Episodios", view["episodes"]),
            ("Movim. último episodio", view["last_moves"]),
            ("Recompensa acumulada", view["reward"]),
            ("Éxitos consecutivos", view["consecutive"]),
            ("Exploración ε", view["epsilon"]),
        )
        row_y = SIDEBAR_TOP + 196
        for label, value in stat_rows:
            self._draw_stat_row(label, value, row_y, inner_right)
            row_y += 24

        separator_y = row_y + 8
        pygame.draw.line(
            self.screen,
            COLOR_SEPARATOR,
            (inner_x, separator_y),
            (inner_right, separator_y),
            1,
        )

        result_heading = self.heading_font.render("RESULTADO", True, COLOR_MUTED)
        self.screen.blit(result_heading, (inner_x, separator_y + 12))

        result_color = COLOR_ERROR if self.training_error else COLOR_TEXT
        result_y = separator_y + 30
        result_y = self._draw_text_wrapped(
            view["result"],
            self.small_font,
            result_color,
            inner_x,
            result_y,
            inner_width,
            line_height=19,
            max_lines=4,
        )
        self._draw_text_wrapped(
            view["path"],
            self.small_font,
            COLOR_MUTED,
            inner_x,
            result_y + 4,
            inner_width,
            line_height=19,
            max_lines=3,
        )

    def _draw_button(self, rect, label, enabled):
        hovered = enabled and rect.collidepoint(pygame.mouse.get_pos())
        color = COLOR_BUTTON_HOVER if hovered else COLOR_BUTTON
        if not enabled:
            color = COLOR_BUTTON_DISABLED

        pygame.draw.rect(self.screen, color, rect, border_radius=7)
        text_color = (
            COLOR_BUTTON_TEXT if enabled else COLOR_BUTTON_TEXT_DISABLED
        )
        surface = self.button_font.render(label, True, text_color)
        text_rect = surface.get_rect(center=rect.center)
        self.screen.blit(surface, text_rect)

    def _draw_stat_row(self, label, value, y, right):
        label_surface = self.small_font.render(label, True, COLOR_MUTED)
        value_surface = self.small_font.render(value, True, COLOR_TEXT)
        value_rect = value_surface.get_rect(topright=(right, y))
        self.screen.blit(label_surface, (SIDEBAR_X + 16, y))
        self.screen.blit(value_surface, value_rect)

    def _draw_text_wrapped(
        self,
        text,
        font,
        color,
        x,
        y,
        max_width,
        line_height,
        max_lines=None,
    ):
        """Dibuja texto con ajuste de línea y devuelve la siguiente coordenada Y."""
        words = text.split()
        lines = []
        current = ""

        for word in words:
            candidate = f"{current} {word}".strip()
            if not current or font.size(candidate)[0] <= max_width:
                current = candidate
            else:
                lines.append(current)
                current = word
        if current:
            lines.append(current)

        if max_lines is not None and len(lines) > max_lines:
            lines = lines[:max_lines]
            last = lines[-1]
            while last and font.size(last + "...")[0] > max_width:
                last = last[:-1]
            lines[-1] = last + "..."

        for index, line in enumerate(lines):
            surface = font.render(line, True, color)
            self.screen.blit(surface, (x, y + index * line_height))

        return y + len(lines) * line_height


def run_visualization(maze=None, agent=None):
    """Crea y ejecuta la aplicación gráfica.

    Args:
        maze: Laberinto ya generado. Si es ``None``, se genera uno nuevo.
        agent: Agente ya creado. Si es ``None``, se crea uno nuevo.
    """
    app = MazeApp(maze=maze, agent=agent)
    app.run()
    return app


if __name__ == "__main__":
    run_visualization()
