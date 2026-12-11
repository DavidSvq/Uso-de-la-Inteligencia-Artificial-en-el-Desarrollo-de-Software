"""Pruebas de Fase 6: visualización (visualization.py).

Las pruebas gráficas usan el controlador de vídeo "dummy" de Pygame para no
abrir una ventana real durante la ejecución automatizada.
"""

import os

os.environ["SDL_VIDEODRIVER"] = "dummy"
os.environ["SDL_AUDIODRIVER"] = "dummy"

import threading
import time
import unittest
from collections import deque
from unittest.mock import patch

import numpy as np
import pygame

from agent import QLearningAgent
from maze import ACTION_DELTAS, COLS, ROWS, Maze
from training import MAX_MOVES_PER_EPISODE
from visualization import (
    CELL_SIZE,
    COLOR_AGENT,
    COLOR_BACKGROUND,
    COLOR_GOAL,
    COLOR_LEARNED_PATH,
    COLOR_PATH,
    COLOR_START,
    COLOR_WALL,
    FPS,
    MAZE_HEIGHT,
    MAZE_ORIGIN,
    MAZE_WIDTH,
    STATUS_COLORS,
    STATUS_LABELS,
    WINDOW_HEIGHT,
    WINDOW_WIDTH,
    MazeApp,
    build_greedy_path,
    build_statistics_view,
    cell_rect,
    get_cell_base_color,
    run_visualization,
)


def make_maze(seed=42):
    maze = Maze(seed=seed)
    maze.generate()
    return maze


def find_cell(maze, predicate):
    for row in range(ROWS):
        for col in range(COLS):
            if predicate((row, col)):
                return (row, col)
    raise AssertionError("No se encontró una celda que cumpla la condición.")


def bfs_path(maze):
    """Camino más corto inicio -> meta (solo para preparar pruebas)."""
    start = maze.start
    goal = maze.goal
    queue = deque([start])
    previous = {start: None}

    while queue:
        current = queue.popleft()
        if current == goal:
            break
        for dr, dc in ACTION_DELTAS.values():
            neighbor = (current[0] + dr, current[1] + dc)
            if neighbor in previous or not maze.is_walkable(neighbor):
                continue
            previous[neighbor] = current
            queue.append(neighbor)

    if goal not in previous:
        return None

    path = []
    current = goal
    while current is not None:
        path.append(current)
        current = previous[current]
    return list(reversed(path))


def make_guided_agent(maze):
    """Agente con valores Q que siguen el camino más corto (para pruebas)."""
    agent = QLearningAgent(epsilon=0.0, seed=0)
    path = bfs_path(maze)
    for current, nxt in zip(path, path[1:]):
        for action, (dr, dc) in ACTION_DELTAS.items():
            if (current[0] + dr, current[1] + dc) == nxt:
                agent.set_q_value(current, action, 1.0)
                break
    return agent


def make_training_result(maze, solved=False):
    agent = make_guided_agent(maze)
    return {
        "agent": agent,
        "maze": maze,
        "episodes": [
            {
                "episode": 1,
                "moves": 17,
                "total_reward": -3.0,
            }
        ],
        "episodes_executed": 1,
        "consecutive_successes": 1,
        "final_epsilon": 0.4567,
        "solved": solved,
    }


class TestCellColors(unittest.TestCase):
    def setUp(self):
        self.maze = make_maze(seed=42)
        self.wall_cell = find_cell(
            self.maze, lambda position: self.maze.is_wall(*position)
        )
        self.path_cell = find_cell(
            self.maze,
            lambda position: self.maze.is_walkable(position)
            and position not in (self.maze.start, self.maze.goal),
        )

    def test_wall_and_path_colors(self):
        self.assertEqual(
            get_cell_base_color(*self.wall_cell, self.maze), COLOR_WALL
        )
        self.assertEqual(
            get_cell_base_color(*self.path_cell, self.maze), COLOR_PATH
        )

    def test_start_and_goal_keep_priority_over_learned_path(self):
        learned = frozenset(
            {self.maze.start, self.maze.goal, self.path_cell}
        )
        self.assertEqual(
            get_cell_base_color(*self.maze.start, self.maze, learned),
            COLOR_START,
        )
        self.assertEqual(
            get_cell_base_color(*self.maze.goal, self.maze, learned),
            COLOR_GOAL,
        )
        self.assertEqual(
            get_cell_base_color(*self.path_cell, self.maze, learned),
            COLOR_LEARNED_PATH,
        )

    def test_cell_rect_covers_ten_by_ten_grid(self):
        positions = {
            cell_rect(row, col).topleft
            for row in range(ROWS)
            for col in range(COLS)
        }
        self.assertEqual(len(positions), ROWS * COLS)
        self.assertEqual(cell_rect(0, 0).width, CELL_SIZE)
        self.assertEqual(cell_rect(0, 0).height, CELL_SIZE)


class TestGreedyPath(unittest.TestCase):
    def setUp(self):
        self.maze = make_maze(seed=42)

    def test_guided_agent_reaches_goal_without_modifying_q(self):
        agent = make_guided_agent(self.maze)
        q_before = agent.q_table.copy()
        epsilon_before = agent.epsilon

        info = build_greedy_path(agent, self.maze)

        expected_path = bfs_path(self.maze)
        self.assertTrue(info["success"])
        self.assertEqual(info["path"], expected_path)
        self.assertEqual(info["moves"], len(expected_path) - 1)
        self.assertEqual(info["path"][0], self.maze.start)
        self.assertEqual(info["path"][-1], self.maze.goal)
        self.assertTrue(np.array_equal(q_before, agent.q_table))
        self.assertEqual(epsilon_before, agent.epsilon)

    def test_path_only_contains_walkable_cells(self):
        agent = make_guided_agent(self.maze)
        info = build_greedy_path(agent, self.maze)
        for position in info["path"]:
            self.assertTrue(self.maze.is_walkable(position))

    def test_max_moves_limits_path_and_can_report_failure(self):
        agent = QLearningAgent(epsilon=0.0, seed=0)
        info = build_greedy_path(agent, self.maze, max_moves=1)

        self.assertFalse(info["success"])
        self.assertEqual(info["moves"], 1)
        self.assertEqual(len(info["path"]), 2)
        self.assertEqual(info["path"][0], self.maze.start)
        self.assertLessEqual(len(info["path"]) - 1, MAX_MOVES_PER_EPISODE)


class TestStatisticsView(unittest.TestCase):
    def setUp(self):
        self.maze = make_maze(seed=42)

    def test_pending_state(self):
        view = build_statistics_view(None, "pending")
        self.assertEqual(view["status"], "Pendiente")
        self.assertEqual(view["episodes"], "—")
        self.assertIn("Iniciar entrenamiento", view["result"])

    def test_running_state(self):
        view = build_statistics_view(None, "running")
        self.assertEqual(view["status"], "En curso")
        self.assertIn("en curso", view["result"])
        self.assertIn("pendiente", view["path"])

    def test_finished_unsolved_state_uses_training_statistics(self):
        result = make_training_result(self.maze, solved=False)
        view = build_statistics_view(
            result,
            "finished",
            learned_path_success=False,
            learned_path_moves=0,
        )

        self.assertEqual(view["status"], "Finalizado")
        self.assertEqual(view["episodes"], "1")
        self.assertEqual(view["last_moves"], "17")
        self.assertEqual(view["reward"], "-3.0")
        self.assertEqual(view["consecutive"], "1")
        self.assertEqual(view["epsilon"], "0.457")
        self.assertIn("no ha encontrado", view["result"])
        self.assertIn("no disponible", view["path"])

    def test_solved_state_with_valid_path(self):
        result = make_training_result(self.maze, solved=True)
        view = build_statistics_view(
            result,
            "solved",
            learned_path_success=True,
            learned_path_moves=12,
        )

        self.assertEqual(view["status"], "Resuelto")
        self.assertIn("resuelto", view["result"])
        self.assertEqual(
            view["path"], "Recorrido aprendido: 12 movimientos"
        )

    def test_solved_state_without_reconstructed_path_is_reported(self):
        result = make_training_result(self.maze, solved=True)
        view = build_statistics_view(
            result, "solved", learned_path_success=False
        )
        self.assertIn("no se pudo reconstruir", view["result"])
        self.assertIn("no disponible", view["path"])

    def test_error_state(self):
        view = build_statistics_view(
            None, "finished", error="ValueError: fallo simulado"
        )
        self.assertIn("Error durante el entrenamiento", view["result"])
        self.assertIn("fallo simulado", view["result"])


class TestMazeApp(unittest.TestCase):
    def setUp(self):
        self.maze = make_maze(seed=42)
        self.app = MazeApp(maze=self.maze)

    def tearDown(self):
        self.app.close()

    def test_window_and_initial_state(self):
        self.assertEqual(self.app.screen.get_size(), (900, 620))
        self.assertEqual(
            pygame.display.get_caption()[0],
            "Maze RL - Reinforcement Learning Demo",
        )
        self.assertEqual(self.app.status, "pending")
        self.assertEqual(self.app.agent_position, self.maze.start)
        self.assertTrue(np.all(self.app.agent.q_table == 0.0))

    def test_render_grid_agent_and_learned_path_colors(self):
        wall_cell = find_cell(
            self.maze, lambda position: self.maze.is_wall(*position)
        )
        path_cell = find_cell(
            self.maze,
            lambda position: self.maze.is_walkable(position)
            and position not in (self.maze.start, self.maze.goal),
        )

        self.app.render()
        wall_color = tuple(
            self.app.screen.get_at(cell_rect(*wall_cell).center)
        )[:3]
        path_color = tuple(
            self.app.screen.get_at(cell_rect(*path_cell).center)
        )[:3]
        goal_corner = cell_rect(*self.maze.goal).topleft
        goal_color = tuple(
            self.app.screen.get_at((goal_corner[0] + 4, goal_corner[1] + 4))
        )[:3]
        agent_center = tuple(
            self.app.screen.get_at(cell_rect(*self.app.agent_position).center)
        )[:3]

        self.assertEqual(wall_color, COLOR_WALL)
        self.assertEqual(path_color, COLOR_PATH)
        self.assertEqual(goal_color, COLOR_GOAL)
        self.assertEqual(agent_center, COLOR_AGENT)

        # El inicio se mantiene visible como borde azul alrededor del agente.
        # Se usa el borde inferior (el borde superior/izquierdo coincide con
        # el marco exterior negro del laberinto).
        start_rect = cell_rect(*self.maze.start)
        start_border = tuple(
            self.app.screen.get_at((start_rect.right - 2, start_rect.bottom - 2))
        )[:3]
        self.assertEqual(start_border, COLOR_START)

        # Sin agente, el inicio muestra su color azul (se evita el centro por
        # la etiqueta "I").
        self.app.agent_position = None
        self.app.learned_path = [self.maze.start, path_cell, self.maze.goal]
        self.app.render()

        start_pixel = cell_rect(*self.maze.start).topleft
        start_color = tuple(
            self.app.screen.get_at((start_pixel[0] + 4, start_pixel[1] + 4))
        )[:3]
        learned_color = tuple(
            self.app.screen.get_at(cell_rect(*path_cell).center)
        )[:3]
        goal_pixel = cell_rect(*self.maze.goal).topleft
        goal_color_with_path = tuple(
            self.app.screen.get_at((goal_pixel[0] + 4, goal_pixel[1] + 4))
        )[:3]

        self.assertEqual(start_color, COLOR_START)
        self.assertEqual(learned_color, COLOR_LEARNED_PATH)
        self.assertEqual(goal_color_with_path, COLOR_GOAL)

    def test_quit_event_stops_the_application(self):
        pygame.event.clear()
        pygame.event.post(pygame.event.Event(pygame.QUIT))
        self.app.handle_events()
        self.assertFalse(self.app.running)

    def test_button_clicks_dispatch_actions(self):
        pygame.event.clear()
        with patch.object(self.app, "start_training") as mock_start:
            pygame.event.post(
                pygame.event.Event(
                    pygame.MOUSEBUTTONDOWN,
                    {
                        "button": 1,
                        "pos": self.app.training_button_rect.center,
                    },
                )
            )
            self.app.handle_events()
            mock_start.assert_called_once()

        pygame.event.clear()
        with patch.object(self.app, "new_maze") as mock_new_maze:
            pygame.event.post(
                pygame.event.Event(
                    pygame.MOUSEBUTTONDOWN,
                    {
                        "button": 1,
                        "pos": self.app.new_maze_button_rect.center,
                    },
                )
            )
            self.app.handle_events()
            mock_new_maze.assert_called_once()

    def test_new_maze_resets_all_previous_state(self):
        old_maze = self.app.maze
        self.app.training_result = {"agent": self.app.agent}
        self.app.training_error = "error anterior"
        self.app.status = "solved"
        self.app.learned_path = [old_maze.start]
        self.app.learned_path_success = True
        self.app.learned_path_moves = 1
        self.app.agent_position = old_maze.goal
        self.app.agent.q_table.fill(5.0)

        self.app.new_maze()

        self.assertIsNot(self.app.maze, old_maze)
        self.assertEqual(self.app.status, "pending")
        self.assertIsNone(self.app.training_result)
        self.assertIsNone(self.app.training_error)
        self.assertEqual(self.app.learned_path, [])
        self.assertFalse(self.app.learned_path_success)
        self.assertEqual(self.app.learned_path_moves, 0)
        self.assertEqual(self.app.agent_position, self.app.maze.start)
        self.assertTrue(np.all(self.app.agent.q_table == 0.0))
        self.assertTrue(self.app.maze.validate()["ok"])

    def test_training_runs_in_background_and_updates_statistics(self):
        result = make_training_result(self.maze, solved=True)

        with patch("visualization.train", return_value=result) as mock_train:
            self.app.start_training()
            self.assertTrue(self.app.is_training())
            started_agent = self.app.agent

            deadline = time.monotonic() + 3.0
            while self.app.is_training() and time.monotonic() < deadline:
                self.app.poll_training()
                time.sleep(0.005)

            self.assertFalse(self.app.is_training())
            mock_train.assert_called_once_with(self.maze, agent=started_agent)

        self.assertIs(self.app.training_result, result)
        self.assertEqual(self.app.status, "solved")
        self.assertTrue(self.app.learned_path_success)
        self.assertEqual(self.app.agent_position, self.maze.goal)
        self.assertTrue(self.app.learned_path)

        view = build_statistics_view(
            self.app.training_result,
            self.app.status,
            learned_path_success=self.app.learned_path_success,
            learned_path_moves=self.app.learned_path_moves,
        )
        self.assertEqual(view["episodes"], "1")
        self.assertEqual(view["status"], "Resuelto")

        self.app.render()

    def test_training_and_new_maze_are_blocked_while_training(self):
        started = threading.Event()
        release = threading.Event()

        def blocking_train(maze, agent=None):
            started.set()
            release.wait(2.0)
            return make_training_result(maze, solved=True)

        with patch(
            "visualization.train", side_effect=blocking_train
        ) as mock_train:
            try:
                self.app.start_training()
                self.assertTrue(started.wait(1.0))

                self.app.start_training()
                self.assertEqual(mock_train.call_count, 1)

                old_maze = self.app.maze
                self.app.new_maze()
                self.assertIs(self.app.maze, old_maze)
            finally:
                release.set()

            deadline = time.monotonic() + 3.0
            while self.app.is_training() and time.monotonic() < deadline:
                self.app.poll_training()
                time.sleep(0.005)

            self.assertFalse(self.app.is_training())


class TestVisualizationConstantsAndHelpers(unittest.TestCase):
    def test_layout_and_color_constants_are_valid(self):
        self.assertEqual(MAZE_WIDTH, CELL_SIZE * COLS)
        self.assertEqual(MAZE_HEIGHT, CELL_SIZE * ROWS)
        self.assertGreater(WINDOW_WIDTH, MAZE_WIDTH)
        self.assertGreater(WINDOW_HEIGHT, MAZE_HEIGHT)
        self.assertGreater(FPS, 0)

        for color in (
            COLOR_BACKGROUND,
            COLOR_WALL,
            COLOR_PATH,
            COLOR_START,
            COLOR_GOAL,
            COLOR_AGENT,
            COLOR_LEARNED_PATH,
        ):
            self.assertEqual(len(color), 3)
            self.assertTrue(all(0 <= c <= 255 for c in color))

        self.assertEqual(set(STATUS_LABELS.keys()), {"pending", "running", "finished", "solved"})
        self.assertEqual(set(STATUS_COLORS.keys()), {"pending", "running", "finished", "solved"})

    def test_cell_rect_coordinates_and_non_overlap(self):
        r00 = cell_rect(0, 0)
        self.assertEqual(r00.topleft, MAZE_ORIGIN)
        r35 = cell_rect(3, 5)
        self.assertEqual(r35.left, MAZE_ORIGIN[0] + 5 * CELL_SIZE)
        self.assertEqual(r35.top, MAZE_ORIGIN[1] + 3 * CELL_SIZE)

        rects = [cell_rect(r, c) for r in range(ROWS) for c in range(COLS)]
        for i, rect in enumerate(rects):
            for other in rects[i + 1 :]:
                self.assertFalse(rect.colliderect(other))

    def test_wall_keeps_priority_even_if_in_learned_path(self):
        maze = make_maze(seed=42)
        wall = find_cell(maze, lambda pos: maze.is_wall(*pos))
        self.assertEqual(get_cell_base_color(*wall, maze, frozenset({wall})), COLOR_WALL)

    def test_build_greedy_path_zero_moves(self):
        maze = make_maze(seed=42)
        agent = make_guided_agent(maze)
        info = build_greedy_path(agent, maze, max_moves=0)

        self.assertFalse(info["success"])
        self.assertEqual(info["moves"], 0)
        self.assertEqual(info["path"], [maze.start])
        self.assertEqual(info["total_reward"], 0.0)
        self.assertIsNone(info["error"])

    def test_build_greedy_path_catches_value_error_on_isolated_start(self):
        maze = Maze(seed=0)
        maze.grid.fill(1)  # WALL
        maze.grid[0, 0] = 0  # start aislado sin vecinos transitables
        agent = QLearningAgent(epsilon=0.0, seed=0)

        info = build_greedy_path(agent, maze, max_moves=10)
        self.assertFalse(info["success"])
        self.assertIsNotNone(info["error"])
        self.assertEqual(info["moves"], 0)
        self.assertEqual(info["path"], [maze.start])

    def test_build_greedy_path_steps_are_contiguous_and_reward_exact(self):
        maze = make_maze(seed=42)
        agent = make_guided_agent(maze)
        info = build_greedy_path(agent, maze)

        self.assertTrue(info["success"])
        for a, b in zip(info["path"], info["path"][1:]):
            manhattan = abs(a[0] - b[0]) + abs(a[1] - b[1])
            self.assertEqual(manhattan, 1)
        expected_reward = (info["moves"] - 1) * (-1.0) + 100.0
        self.assertAlmostEqual(info["total_reward"], expected_reward)

    def test_statistics_view_edge_cases(self):
        maze = make_maze(seed=42)

        # finished con recorrido válido aunque solved=False
        res = make_training_result(maze, solved=False)
        view = build_statistics_view(res, "finished", learned_path_success=True, learned_path_moves=14)
        self.assertIn("ha encontrado un recorrido válido", view["result"])
        self.assertEqual(view["path"], "Recorrido aprendido: 14 movimientos")

        # training_result sin episodios
        res_empty = dict(res)
        res_empty["episodes"] = []
        view_empty = build_statistics_view(res_empty, "finished", learned_path_success=False)
        self.assertEqual(view_empty["last_moves"], "—")
        self.assertEqual(view_empty["reward"], "—")

        # estado desconocido usa el nombre tal cual
        view_unknown = build_statistics_view(None, "custom_status")
        self.assertEqual(view_unknown["status"], "custom_status")

        # running tiene prioridad sobre error
        view_running = build_statistics_view(res, "running", error="Error previo")
        self.assertIn("en curso", view_running["result"])


class TestMazeAppExtended(unittest.TestCase):
    def setUp(self):
        self.maze = make_maze(seed=42)
        self.app = MazeApp(maze=self.maze)

    def tearDown(self):
        self.app.close()

    def test_default_constructor_generates_valid_maze_and_agent(self):
        self.app.close()
        self.app = MazeApp()
        self.assertTrue(self.app.maze.validate()["ok"])
        self.assertEqual(self.app.agent.q_table.shape, (ROWS, COLS, 4))
        self.assertEqual(self.app.agent_position, self.app.maze.start)

    def test_constructor_rejects_incompatible_agent_dimensions(self):
        with self.assertRaises(ValueError):
            MazeApp(maze=self.maze, agent=QLearningAgent(rows=5, cols=5))

    def test_escape_key_stops_application(self):
        pygame.event.clear()
        pygame.event.post(pygame.event.Event(pygame.KEYDOWN, {"key": pygame.K_ESCAPE}))
        self.app.handle_events()
        self.assertFalse(self.app.running)

    def test_non_left_click_and_outside_click_do_not_trigger_buttons(self):
        pygame.event.clear()
        with patch.object(self.app, "start_training") as mock_start, patch.object(
            self.app, "new_maze"
        ) as mock_new:
            # Clic derecho sobre el botón de entrenar
            pygame.event.post(
                pygame.event.Event(
                    pygame.MOUSEBUTTONDOWN,
                    {"button": 3, "pos": self.app.training_button_rect.center},
                )
            )
            # Clic izquierdo fuera de los botones (esquina superior izquierda)
            pygame.event.post(
                pygame.event.Event(
                    pygame.MOUSEBUTTONDOWN,
                    {"button": 1, "pos": (0, 0)},
                )
            )
            self.app.handle_events()
            mock_start.assert_not_called()
            mock_new.assert_not_called()

    def test_poll_training_noop_when_idle(self):
        self.assertEqual(self.app.status, "pending")
        self.app.poll_training()
        self.assertEqual(self.app.status, "pending")

    def test_poll_training_handles_worker_exception_cleanly(self):
        with patch("visualization.train", side_effect=RuntimeError("fallo en hilo")):
            self.app.start_training()
            deadline = time.monotonic() + 3.0
            while self.app.is_training() and time.monotonic() < deadline:
                self.app.poll_training()
                time.sleep(0.005)

        self.assertFalse(self.app.is_training())
        self.assertEqual(self.app.status, "finished")
        self.assertIn("RuntimeError", self.app.training_error)
        self.assertIn("fallo en hilo", self.app.training_error)
        self.assertEqual(self.app.agent_position, self.maze.start)
        self.app.render()

    def test_poll_training_handles_build_greedy_path_exception(self):
        result = make_training_result(self.maze, solved=True)
        with patch("visualization.train", return_value=result), patch(
            "visualization.build_greedy_path", side_effect=RuntimeError("error ruta")
        ):
            self.app.start_training()
            deadline = time.monotonic() + 3.0
            while self.app.is_training() and time.monotonic() < deadline:
                self.app.poll_training()
                time.sleep(0.005)

        self.assertEqual(self.app.status, "finished")
        self.assertIn("error ruta", self.app.training_error)
        self.assertEqual(self.app.agent_position, self.maze.start)
        self.app.render()

    def test_poll_training_unsolved_with_and_without_valid_path(self):
        # Caso 1: solved=False pero el agente guiado sí llega a la meta
        result_ok_path = make_training_result(self.maze, solved=False)
        with patch("visualization.train", return_value=result_ok_path):
            self.app.start_training()
            deadline = time.monotonic() + 3.0
            while self.app.is_training() and time.monotonic() < deadline:
                self.app.poll_training()
                time.sleep(0.005)

        self.assertEqual(self.app.status, "finished")
        self.assertTrue(self.app.learned_path_success)
        self.assertEqual(self.app.agent_position, self.maze.goal)
        self.app.render()

        # Caso 2: solved=False y build_greedy_path falla
        with patch("visualization.train", return_value=result_ok_path), patch(
            "visualization.build_greedy_path",
            return_value={"success": False, "path": [self.maze.start], "moves": 0, "total_reward": 0.0, "error": None},
        ):
            self.app.start_training()
            deadline = time.monotonic() + 3.0
            while self.app.is_training() and time.monotonic() < deadline:
                self.app.poll_training()
                time.sleep(0.005)

        self.assertEqual(self.app.status, "finished")
        self.assertFalse(self.app.learned_path_success)
        self.assertEqual(self.app.learned_path, [])
        self.assertEqual(self.app.agent_position, self.maze.start)
        self.app.render()

    def test_draw_text_wrapped_handles_empty_multiline_and_truncation(self):
        y0 = 100
        # Texto vacío no avanza Y
        y_empty = self.app._draw_text_wrapped("", self.app.small_font, (0, 0, 0), 10, y0, 120, 18)
        self.assertEqual(y_empty, y0)

        # Texto largo con max_lines=2 se recorta exactamente a 2 líneas
        long_text = " ".join(["palabra"] * 40)
        y_trunc = self.app._draw_text_wrapped(
            long_text, self.app.small_font, (0, 0, 0), 10, y0, 80, 20, max_lines=2
        )
        self.assertEqual(y_trunc, y0 + 2 * 20)

    def test_run_visualization_creates_and_runs_app(self):
        with patch("visualization.MazeApp") as mock_app_cls:
            instance = mock_app_cls.return_value
            returned = run_visualization(maze=self.maze, agent=self.app.agent)
            self.assertIs(returned, instance)
            mock_app_cls.assert_called_once_with(maze=self.maze, agent=self.app.agent)
            instance.run.assert_called_once_with()


if __name__ == "__main__":
    unittest.main()
