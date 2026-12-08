"""Pruebas unitarias del agente Q-Learning (Fase 4).

Estas pruebas usan solo unittest (biblioteca estándar) y las dependencias ya
aprobadas (numpy). No requieren dependencias adicionales.
"""

import unittest

import numpy as np

from agent import (
    ACTIONS,
    DEFAULT_ALPHA,
    DEFAULT_EPSILON,
    DEFAULT_EPSILON_DECAY,
    DEFAULT_EPSILON_MIN,
    DEFAULT_GAMMA,
    NUM_ACTIONS,
    QLearningAgent,
    REWARD_GOAL,
    REWARD_MOVE,
    REWARD_WALL,
)
from maze import ACTION_DELTAS, DOWN, LEFT, Maze, RIGHT, UP


class TestQTableCreation(unittest.TestCase):
    def test_default_shape_and_initialization(self):
        agent = QLearningAgent()
        self.assertEqual(agent.q_table.shape, (10, 10, 4))
        self.assertTrue(np.all(agent.q_table == 0.0))
        self.assertEqual(agent.q_table.dtype, np.float64)

    def test_default_parameters_from_agents_md(self):
        agent = QLearningAgent()
        self.assertEqual(agent.alpha, DEFAULT_ALPHA)
        self.assertEqual(agent.gamma, DEFAULT_GAMMA)
        self.assertEqual(agent.epsilon, DEFAULT_EPSILON)
        self.assertEqual(agent.epsilon_min, DEFAULT_EPSILON_MIN)
        self.assertEqual(agent.epsilon_decay, DEFAULT_EPSILON_DECAY)

    def test_reset_q_table(self):
        agent = QLearningAgent()
        agent.set_q_value((0, 0), UP, 1.23)
        agent.reset_q_table()
        self.assertTrue(np.all(agent.q_table == 0.0))


class TestStateAndActionRepresentation(unittest.TestCase):
    def test_state_validation_rejects_out_of_range(self):
        agent = QLearningAgent()
        with self.assertRaises(ValueError):
            agent.get_q_values((-1, 0))
        with self.assertRaises(ValueError):
            agent.get_q_values((10, 0))

    def test_action_validation_rejects_invalid_action(self):
        agent = QLearningAgent()
        with self.assertRaises(ValueError):
            agent.get_q_value((0, 0), 99)

    def test_actions_match_maze_representation(self):
        self.assertEqual(ACTIONS, (UP, DOWN, LEFT, RIGHT))
        self.assertEqual(NUM_ACTIONS, 4)
        self.assertEqual(ACTIONS, (0, 1, 2, 3))


class TestRewards(unittest.TestCase):
    def test_reward_values_match_agents_md(self):
        self.assertEqual(REWARD_GOAL, 100)
        self.assertEqual(REWARD_WALL, -5)
        self.assertEqual(REWARD_MOVE, -1)

    def test_calculate_reward(self):
        agent = QLearningAgent()
        self.assertEqual(agent.calculate_reward(moved=False, hit_wall=False, reached_goal=True), 100)
        self.assertEqual(agent.calculate_reward(moved=False, hit_wall=True, reached_goal=False), -5)
        self.assertEqual(agent.calculate_reward(moved=True, hit_wall=False, reached_goal=False), -1)


class TestEpsilonGreedy(unittest.TestCase):
    def test_exploration_selects_action_from_valid_actions(self):
        maze = Maze(seed=10)
        maze.generate()
        state = maze.start
        valid_actions = maze.get_valid_actions(state)

        agent = QLearningAgent(epsilon=1.0, seed=0)  # siempre explora
        for _ in range(50):
            action = agent.select_action(state, maze)
            self.assertIn(action, valid_actions)

    def test_exploration_never_picks_invalid_action(self):
        maze = Maze(seed=11)
        maze.generate()
        agent = QLearningAgent(epsilon=1.0, seed=123)

        # probar en varias celdas transitables
        walkable_states = [
            (r, c)
            for r in range(maze.rows)
            for c in range(maze.cols)
            if maze.is_walkable((r, c))
        ]
        for state in walkable_states[:20]:
            valid = set(maze.get_valid_actions(state))
            for _ in range(20):
                self.assertIn(agent.select_action(state, maze), valid)

    def test_exploitation_selects_best_q_action(self):
        maze = Maze(seed=12)
        maze.generate()
        state = maze.start
        valid_actions = maze.get_valid_actions(state)

        agent = QLearningAgent(epsilon=0.0, seed=0)  # solo explotación
        # forzamos un valor alto en una acción válida concreta
        target_action = valid_actions[0]
        agent.set_q_value(state, target_action, 10.0)
        for other in valid_actions[1:]:
            agent.set_q_value(state, other, -1.0)

        for _ in range(20):
            self.assertEqual(agent.select_action(state, maze), target_action)

    def test_greedy_only_ignores_epsilon(self):
        maze = Maze(seed=13)
        maze.generate()
        state = maze.start
        valid_actions = maze.get_valid_actions(state)
        target_action = valid_actions[0]

        agent = QLearningAgent(epsilon=1.0, seed=0)  # epsilon alto pero greedy_only=True
        agent.set_q_value(state, target_action, 5.0)
        for other in valid_actions[1:]:
            agent.set_q_value(state, other, 0.0)

        for _ in range(20):
            self.assertEqual(agent.select_action(state, maze, greedy_only=True), target_action)

    def test_tie_break_is_among_best_actions_only(self):
        maze = Maze(seed=14)
        maze.generate()

        # Buscar un estado con al menos 2 acciones válidas.
        state = None
        valid_actions = None
        for r in range(maze.rows):
            for c in range(maze.cols):
                if not maze.is_walkable((r, c)):
                    continue
                actions = maze.get_valid_actions((r, c))
                if len(actions) >= 2:
                    state = (r, c)
                    valid_actions = actions
                    break
            if state is not None:
                break

        self.assertIsNotNone(state, "Debe existir algún estado con >=2 acciones válidas")

        agent = QLearningAgent(epsilon=0.0, seed=42)
        # empate entre dos primeras acciones válidas, las demás peores
        agent.set_q_value(state, valid_actions[0], 3.0)
        agent.set_q_value(state, valid_actions[1], 3.0)
        for other in valid_actions[2:]:
            agent.set_q_value(state, other, -1.0)

        seen = set()
        for _ in range(100):
            seen.add(agent.select_action(state, maze))
        self.assertTrue(seen.issubset({valid_actions[0], valid_actions[1]}))
        self.assertEqual(seen, {valid_actions[0], valid_actions[1]})


class TestQLearningUpdate(unittest.TestCase):
    def test_update_q_non_terminal(self):
        agent = QLearningAgent(alpha=0.1, gamma=0.9, epsilon=0.0)
        state = (0, 0)
        action = RIGHT
        next_state = (0, 1)
        reward = -1

        # max Q futuro = 2.0
        agent.set_q_value(next_state, UP, 1.0)
        agent.set_q_value(next_state, RIGHT, 2.0)
        agent.set_q_value((0, 0), RIGHT, 0.0)

        new_q = agent.update_q(state, action, reward, next_state, done=False)
        # Q = 0 + 0.1 * (-1 + 0.9*2.0 - 0) = 0.1 * (0.8) = 0.08
        self.assertAlmostEqual(new_q, 0.08)
        self.assertAlmostEqual(agent.get_q_value(state, action), 0.08)

    def test_update_q_terminal_ignores_future_value(self):
        agent = QLearningAgent(alpha=0.1, gamma=0.9, epsilon=0.0)
        state = (1, 1)
        action = DOWN
        next_state = (2, 1)
        reward = 100

        # Aunque el siguiente estado tenga valores altos, done=True debe ignorarlos
        agent.set_q_value(next_state, UP, 999.0)
        agent.set_q_value(next_state, RIGHT, 999.0)
        agent.set_q_value(state, action, 0.0)

        new_q = agent.update_q(state, action, reward, next_state, done=True)
        # Q = 0 + 0.1 * (100 + 0 - 0) = 10.0
        self.assertAlmostEqual(new_q, 10.0)
        self.assertAlmostEqual(agent.get_q_value(state, action), 10.0)

    def test_update_modifies_only_target_state_action(self):
        agent = QLearningAgent(alpha=0.1, gamma=0.9)
        agent.q_table.fill(0.5)
        before = agent.q_table.copy()

        state = (3, 4)
        action = LEFT
        agent.update_q(state, action, reward=-1, next_state=(3, 3), done=False)

        # Solo cambia (3,4,LEFT)
        changed_mask = np.zeros_like(before, dtype=bool)
        changed_mask[3, 4, LEFT] = True
        self.assertTrue(np.allclose(agent.q_table[~changed_mask], before[~changed_mask]))
        self.assertFalse(np.isclose(agent.q_table[3, 4, LEFT], before[3, 4, LEFT]))


class TestDecayAndIntegrationWithMaze(unittest.TestCase):
    def test_epsilon_decay_and_minimum(self):
        agent = QLearningAgent(epsilon=1.0, epsilon_min=0.01, epsilon_decay=0.5)
        agent.decay_epsilon()
        self.assertAlmostEqual(agent.epsilon, 0.5)
        for _ in range(20):
            agent.decay_epsilon()
        self.assertGreaterEqual(agent.epsilon, 0.01)
        self.assertAlmostEqual(agent.epsilon, 0.01)

    def test_agent_respects_maze_valid_moves(self):
        maze = Maze(seed=99)
        maze.generate()
        agent = QLearningAgent(epsilon=1.0, seed=7)

        # Simular varios pasos usando solo interfaz de maze y agente
        state = maze.start
        for _ in range(200):
            action = agent.select_action(state, maze)
            self.assertTrue(maze.can_move(state, action) or maze.move(state, action) == state)
            # acción debe ser válida según el entorno
            self.assertIn(action, maze.get_valid_actions(state))

            step = maze.step(state, action)
            reward = agent.calculate_reward(
                moved=step["moved"],
                hit_wall=step["hit_wall"],
                reached_goal=step["reached_goal"],
            )
            next_state = step["position"]
            agent.update_q(state, action, reward, next_state, done=step["reached_goal"])

            # el estado siguiente nunca debe ser muro ni estar fuera
            self.assertTrue(maze.in_bounds(next_state))
            self.assertTrue(maze.is_walkable(next_state))

            if step["reached_goal"]:
                state = maze.start
            else:
                state = next_state

    def test_q_table_changes_during_learning(self):
        maze = Maze(seed=5)
        maze.generate()
        agent = QLearningAgent(alpha=0.1, gamma=0.9, epsilon=1.0, seed=5)

        before = agent.q_table.copy()
        state = maze.start
        # ejecutar algunos pasos de aprendizaje
        for _ in range(100):
            action = agent.select_action(state, maze)
            step = maze.step(state, action)
            reward = agent.calculate_reward(step["moved"], step["hit_wall"], step["reached_goal"])
            agent.update_q(state, action, reward, step["position"], step["reached_goal"])
            state = maze.start if step["reached_goal"] else step["position"]

        self.assertFalse(np.array_equal(before, agent.q_table))
        self.assertTrue(np.any(agent.q_table != 0.0))

    def test_terminal_update_on_goal_uses_reward_100(self):
        maze = Maze(seed=1)
        maze.generate()
        agent = QLearningAgent(alpha=0.1, gamma=0.9, epsilon=0.0, seed=1)

        # localizar una celda adyacente a la meta y la acción que lleva a la meta
        goal_adj = None
        goal_action = None
        for action, (dr, dc) in ACTION_DELTAS.items():
            nr, nc = maze.goal[0] - dr, maze.goal[1] - dc
            candidate = (nr, nc)
            if maze.in_bounds(candidate) and maze.is_walkable(candidate) and maze.can_move(candidate, action):
                if maze.move(candidate, action) == maze.goal:
                    goal_adj = candidate
                    goal_action = action
                    break

        self.assertIsNotNone(goal_adj)
        self.assertIsNotNone(goal_action)

        step = maze.step(goal_adj, goal_action)
        self.assertTrue(step["reached_goal"])
        reward = agent.calculate_reward(step["moved"], step["hit_wall"], step["reached_goal"])
        self.assertEqual(reward, 100)

        new_q = agent.update_q(goal_adj, goal_action, reward, step["position"], done=True)
        self.assertAlmostEqual(new_q, 10.0)  # alpha * 100 con Q inicial 0


if __name__ == "__main__":
    unittest.main()
