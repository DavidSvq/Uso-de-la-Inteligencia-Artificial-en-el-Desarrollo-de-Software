"""Pruebas de Fase 7: integración de componentes y punto de entrada (main.py).

Las pruebas gráficas usan el controlador de vídeo "dummy" de Pygame para no
abrir una ventana real durante la ejecución automatizada.
"""

import os

os.environ["SDL_VIDEODRIVER"] = "dummy"
os.environ["SDL_AUDIODRIVER"] = "dummy"

import time
import unittest
from unittest.mock import patch

import numpy as np
import pygame

from agent import QLearningAgent
from main import create_agent, create_application, create_maze, main
from maze import COLS, ROWS
from training import train
from visualization import build_statistics_view


def wait_for_training(app, timeout=20.0):
    """Espera a que el hilo de entrenamiento entregue su resultado."""
    deadline = time.monotonic() + timeout
    while app.is_training() and time.monotonic() < deadline:
        app.poll_training()
        time.sleep(0.005)


def fast_train(maze, agent=None):
    """Entrenamiento real y corto para las pruebas de integración."""
    return train(
        maze,
        max_episodes=10,
        max_moves_per_episode=20,
        consecutive_successes_to_stop=100,
        seed=3,
        agent=agent,
    )


class TestFactories(unittest.TestCase):
    def test_create_maze_returns_valid_generated_maze(self):
        maze = create_maze(seed=3)

        self.assertEqual(maze.grid.shape, (ROWS, COLS))
        self.assertTrue(maze.validate()["ok"])
        self.assertTrue(maze.has_path())

    def test_create_maze_is_reproducible_with_seed(self):
        first = create_maze(seed=3)
        second = create_maze(seed=3)

        self.assertTrue(np.array_equal(first.grid, second.grid))
        self.assertEqual(first.start, second.start)
        self.assertEqual(first.goal, second.goal)

    def test_create_agent_starts_with_empty_q_table(self):
        agent = create_agent()

        self.assertEqual(agent.q_table.shape, (ROWS, COLS, 4))
        self.assertTrue(np.all(agent.q_table == 0.0))
        self.assertEqual(agent.epsilon, 1.0)


class TestApplicationWiring(unittest.TestCase):
    def setUp(self):
        self.maze = create_maze(seed=3)
        self.agent = create_agent(seed=3)
        self.app = create_application(maze=self.maze, agent=self.agent)

    def tearDown(self):
        self.app.close()

    def test_application_uses_given_maze_and_agent(self):
        self.assertIs(self.app.maze, self.maze)
        self.assertIs(self.app.agent, self.agent)
        self.assertEqual(self.app.agent_position, self.maze.start)
        self.assertEqual(self.app.status, "pending")
        self.assertIsNone(self.app.training_result)

    def test_application_rejects_incompatible_agent(self):
        with self.assertRaises(ValueError):
            create_application(
                maze=self.maze, agent=QLearningAgent(rows=5, cols=5)
            )

    def test_main_runs_application_and_returns_zero(self):
        with patch("main.MazeApp") as mock_app_class:
            instance = mock_app_class.return_value
            exit_code = main()

        self.assertEqual(exit_code, 0)
        mock_app_class.assert_called_once()
        instance.run.assert_called_once_with()

    def test_run_exits_cleanly_on_quit_event(self):
        pygame.event.clear()
        pygame.event.post(pygame.event.Event(pygame.QUIT))

        self.app.run()

        self.assertFalse(self.app.running)

    def test_training_uses_a_new_agent_created_by_the_application(self):
        initial_agent = self.app.agent
        observed = {}

        def fake_train(maze, agent=None):
            observed["agent"] = agent
            return {
                "agent": agent,
                "maze": maze,
                "episodes": [{"moves": 5, "total_reward": -5.0}],
                "episodes_executed": 1,
                "consecutive_successes": 0,
                "final_epsilon": 0.995,
                "solved": False,
            }

        with patch("visualization.train", side_effect=fake_train):
            self.app.start_training()
            training_agent = self.app.agent
            wait_for_training(self.app)

        self.assertIsNot(training_agent, initial_agent)
        self.assertTrue(np.all(training_agent.q_table == 0.0))
        self.assertIs(observed["agent"], training_agent)
        self.assertIs(self.app.agent, training_agent)


class TestApplicationTrainingFlow(unittest.TestCase):
    def setUp(self):
        self.maze = create_maze(seed=3)
        self.agent = create_agent(seed=3)
        self.app = create_application(maze=self.maze, agent=self.agent)

    def tearDown(self):
        self.app.close()

    def test_full_flow_updates_statistics_and_result(self):
        with patch("visualization.train", side_effect=fast_train):
            self.app.start_training()
            self.assertTrue(self.app.is_training())
            training_agent = self.app.agent
            wait_for_training(self.app)

        self.assertFalse(self.app.is_training())

        result = self.app.training_result
        self.assertIsNotNone(result)
        self.assertEqual(result["episodes_executed"], 10)
        self.assertIs(result["agent"], training_agent)
        self.assertFalse(np.all(training_agent.q_table == 0.0))

        view = build_statistics_view(
            result,
            self.app.status,
            learned_path_success=self.app.learned_path_success,
            learned_path_moves=self.app.learned_path_moves,
        )
        self.assertEqual(view["episodes"], "10")
        self.assertIn(view["status"], ("Finalizado", "Resuelto"))

        if self.app.learned_path_success:
            self.assertEqual(self.app.learned_path[0], self.maze.start)
            self.assertEqual(self.app.learned_path[-1], self.maze.goal)
            for position in self.app.learned_path:
                self.assertTrue(self.maze.is_walkable(position))
            self.assertEqual(self.app.agent_position, self.maze.goal)
        else:
            self.assertEqual(self.app.learned_path, [])
            self.assertEqual(self.app.agent_position, self.maze.start)

        self.app.render()

    def test_new_maze_resets_maze_agent_q_and_statistics(self):
        with patch("visualization.train", side_effect=fast_train):
            self.app.start_training()
            wait_for_training(self.app)

        old_maze = self.app.maze
        old_agent = self.app.agent

        self.app.new_maze()

        self.assertIsNot(self.app.maze, old_maze)
        self.assertIsNot(self.app.agent, old_agent)
        self.assertTrue(np.all(self.app.agent.q_table == 0.0))
        self.assertEqual(self.app.status, "pending")
        self.assertIsNone(self.app.training_result)
        self.assertIsNone(self.app.training_error)
        self.assertEqual(self.app.learned_path, [])
        self.assertFalse(self.app.learned_path_success)
        self.assertEqual(self.app.learned_path_moves, 0)
        self.assertEqual(self.app.agent_position, self.app.maze.start)
        self.assertTrue(self.app.maze.validate()["ok"])


class TestMainFactoriesAndLifecycleExtended(unittest.TestCase):
    def test_create_maze_without_seed_returns_valid_maze(self):
        maze = create_maze()
        self.assertTrue(maze.validate()["ok"])
        self.assertTrue(maze.has_path())

    def test_create_agent_with_seed_is_reproducible(self):
        maze = create_maze(seed=5)
        a1 = create_agent(seed=123)
        a2 = create_agent(seed=123)
        seq1 = [a1.select_action(maze.start, maze) for _ in range(15)]
        seq2 = [a2.select_action(maze.start, maze) for _ in range(15)]
        self.assertEqual(seq1, seq2)

    def test_create_application_default_and_partial_args(self):
        # Sin argumentos
        app1 = create_application()
        try:
            self.assertTrue(app1.maze.validate()["ok"])
            self.assertEqual(app1.agent.q_table.shape, (ROWS, COLS, 4))
            self.assertTrue(np.all(app1.agent.q_table == 0.0))
        finally:
            app1.close()

        # Solo maze
        maze = create_maze(seed=8)
        app2 = create_application(maze=maze)
        try:
            self.assertIs(app2.maze, maze)
            self.assertTrue(np.all(app2.agent.q_table == 0.0))
        finally:
            app2.close()

        # Solo agent
        agent = create_agent(seed=8)
        app3 = create_application(agent=agent)
        try:
            self.assertIs(app3.agent, agent)
            self.assertTrue(app3.maze.validate()["ok"])
        finally:
            app3.close()

    def test_full_ui_event_cycle_start_new_maze_and_escape(self):
        app = create_application(maze=create_maze(seed=9), agent=create_agent(seed=9))
        try:
            with patch("visualization.train", side_effect=fast_train):
                # 1) Clic en Iniciar entrenamiento
                pygame.event.clear()
                pygame.event.post(
                    pygame.event.Event(
                        pygame.MOUSEBUTTONDOWN,
                        {"button": 1, "pos": app.training_button_rect.center},
                    )
                )
                app.handle_events()
                self.assertTrue(app.is_training())
                app.render()
                wait_for_training(app)
                self.assertFalse(app.is_training())
                app.render()

            # 2) Clic en Nuevo laberinto
            old_maze = app.maze
            pygame.event.clear()
            pygame.event.post(
                pygame.event.Event(
                    pygame.MOUSEBUTTONDOWN,
                    {"button": 1, "pos": app.new_maze_button_rect.center},
                )
            )
            app.handle_events()
            self.assertIsNot(app.maze, old_maze)
            self.assertEqual(app.status, "pending")
            app.render()

            # 3) Tecla ESC cierra la aplicación
            pygame.event.clear()
            pygame.event.post(pygame.event.Event(pygame.KEYDOWN, {"key": pygame.K_ESCAPE}))
            app.handle_events()
            self.assertFalse(app.running)
        finally:
            app.close()


if __name__ == "__main__":
    unittest.main()
