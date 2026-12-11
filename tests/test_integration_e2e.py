"""Pruebas de integración extremo a extremo (E2E) del sistema Maze RL.

Verifica sin mocks el cumplimiento conjunto de los requisitos de AGENTS.md:
- Generación de laberintos válidos y resolubles.
- Entrenamiento Q-Learning completo hasta convergencia.
- Reconstrucción de recorrido greedy válido y contiguo hasta la meta.
- Reinicio limpio de la tabla Q al cambiar de laberinto.
- Integración completa con la interfaz gráfica en modo headless.
"""

import os

os.environ["SDL_VIDEODRIVER"] = "dummy"
os.environ["SDL_AUDIODRIVER"] = "dummy"

import time
import unittest

import numpy as np

from main import create_agent, create_application, create_maze
from maze import COLS, ROWS
from training import (
    CONSECUTIVE_SUCCESSES_TO_STOP,
    MAX_EPISODES,
    evaluate_greedy,
    train,
)
from visualization import build_greedy_path, build_statistics_view


class TestEndToEndRLPipeline(unittest.TestCase):
    def test_multiple_random_mazes_converge_and_produce_valid_greedy_path(self):
        """Entrena desde cero sobre varios laberintos reales y valida la política aprendida."""
        for seed in (1, 3, 9):
            with self.subTest(seed=seed):
                maze = create_maze(seed=seed)
                self.assertTrue(maze.validate()["ok"])
                self.assertTrue(maze.has_path())

                result = train(maze, seed=seed)
                self.assertTrue(result["solved"])
                self.assertEqual(result["stop_reason"], "consecutive_greedy_successes")
                self.assertEqual(
                    result["consecutive_successes"], CONSECUTIVE_SUCCESSES_TO_STOP
                )
                self.assertLessEqual(result["episodes_executed"], MAX_EPISODES)

                # La evaluación greedy debe alcanzar la meta sin alterar Q ni epsilon
                q_before = result["agent"].q_table.copy()
                eps_before = result["agent"].epsilon
                eval_res = evaluate_greedy(result["agent"], maze)
                self.assertTrue(eval_res["success"])
                self.assertTrue(np.array_equal(q_before, result["agent"].q_table))
                self.assertEqual(eps_before, result["agent"].epsilon)

                # El recorrido reconstruido debe ir de start a goal paso a paso por celdas transitables
                path_info = build_greedy_path(result["agent"], maze)
                self.assertTrue(path_info["success"])
                self.assertIsNone(path_info["error"])
                self.assertEqual(path_info["path"][0], maze.start)
                self.assertEqual(path_info["path"][-1], maze.goal)
                for pos in path_info["path"]:
                    self.assertTrue(maze.in_bounds(pos))
                    self.assertTrue(maze.is_walkable(pos))
                for a, b in zip(path_info["path"], path_info["path"][1:]):
                    self.assertEqual(abs(a[0] - b[0]) + abs(a[1] - b[1]), 1)

    def test_sequential_mazes_start_training_from_scratch(self):
        """Entrenar en un segundo laberinto no conserva conocimiento del primero."""
        maze1 = create_maze(seed=100)
        res1 = train(maze1, max_episodes=30, seed=100)
        self.assertFalse(np.all(res1["agent"].q_table == 0.0))

        maze2 = create_maze(seed=200)
        res2 = train(maze2, max_episodes=1, max_moves_per_episode=1, seed=200)
        self.assertIsNot(res1["agent"], res2["agent"])
        # Tras 1 único movimiento en maze2, como máximo 1 celda de la tabla Q habrá cambiado.
        nonzero_count = int(np.count_nonzero(res2["agent"].q_table))
        self.assertLessEqual(nonzero_count, 1)

    def test_full_app_e2e_real_training_and_new_maze_without_mocks(self):
        """Ejecuta la aplicación gráfica real (dummy video) con entrenamiento real completo."""
        maze = create_maze(seed=3)
        agent = create_agent(seed=3)
        app = create_application(maze=maze, agent=agent)
        try:
            app.render()
            self.assertEqual(app.status, "pending")

            # Entrenamiento real en hilo de fondo (sin mocks)
            app.start_training()
            self.assertTrue(app.is_training())

            deadline = time.monotonic() + 30.0
            while app.is_training() and time.monotonic() < deadline:
                app.poll_training()
                app.render()
                time.sleep(0.01)

            self.assertFalse(app.is_training())
            self.assertIsNone(app.training_error)
            self.assertIsNotNone(app.training_result)
            self.assertIn(app.status, ("solved", "finished"))

            if app.learned_path_success:
                self.assertEqual(app.agent_position, maze.goal)
                self.assertEqual(app.learned_path[0], maze.start)
                self.assertEqual(app.learned_path[-1], maze.goal)
            else:
                self.assertEqual(app.agent_position, maze.start)
                self.assertEqual(app.learned_path, [])

            view = build_statistics_view(
                app.training_result,
                app.status,
                learned_path_success=app.learned_path_success,
                learned_path_moves=app.learned_path_moves,
            )
            self.assertIn(view["status"], ("Resuelto", "Finalizado"))
            app.render()

            # Generar un nuevo laberinto limpia todo y deja el estado listo desde cero
            app.new_maze()
            self.assertEqual(app.status, "pending")
            self.assertIsNone(app.training_result)
            self.assertEqual(app.learned_path, [])
            self.assertEqual(app.agent.q_table.shape, (ROWS, COLS, 4))
            self.assertTrue(np.all(app.agent.q_table == 0.0))
            app.render()
        finally:
            app.close()


if __name__ == "__main__":
    unittest.main()
