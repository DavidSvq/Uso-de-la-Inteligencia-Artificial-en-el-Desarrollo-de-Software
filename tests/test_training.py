"""Pruebas de Fase 5: entrenamiento (training.py)."""

import unittest
from unittest.mock import patch

import numpy as np

from agent import QLearningAgent
from maze import Maze
from training import (
    CONSECUTIVE_SUCCESSES_TO_STOP,
    MAX_EPISODES,
    MAX_MOVES_PER_EPISODE,
    evaluate_greedy,
    run_episode,
    train,
)


class TestRunEpisode(unittest.TestCase):
    def test_starts_at_maze_start_and_respects_max_moves(self):
        maze = Maze(seed=10)
        maze.generate()
        agent = QLearningAgent(seed=10)

        result = run_episode(agent, maze, max_moves=5, learn=True, greedy=False)

        self.assertIn("success", result)
        self.assertIn("moves", result)
        self.assertLessEqual(result["moves"], 5)
        self.assertGreaterEqual(result["moves"], 1)
        self.assertIsInstance(result["total_reward"], float)

    def test_learn_updates_q_table(self):
        maze = Maze(seed=11)
        maze.generate()
        agent = QLearningAgent(seed=11)
        before = agent.q_table.copy()

        run_episode(agent, maze, max_moves=20, learn=True, greedy=False)

        self.assertFalse(np.array_equal(before, agent.q_table))

    def test_no_learn_does_not_update_q_table(self):
        maze = Maze(seed=12)
        maze.generate()
        agent = QLearningAgent(seed=12)
        before = agent.q_table.copy()

        run_episode(agent, maze, max_moves=20, learn=False, greedy=False)

        self.assertTrue(np.array_equal(before, agent.q_table))

    def test_evaluate_greedy_does_not_change_q_or_epsilon(self):
        maze = Maze(seed=13)
        maze.generate()
        agent = QLearningAgent(seed=13, epsilon=0.5)
        # give some q values so greedy has preferences
        agent.q_table[:] = 0.01
        q_before = agent.q_table.copy()
        epsilon_before = agent.epsilon

        result = evaluate_greedy(agent, maze, max_moves=30)

        self.assertTrue(np.array_equal(q_before, agent.q_table))
        self.assertEqual(epsilon_before, agent.epsilon)
        self.assertIn(result["success"], (True, False))


class TestTrainControlFlow(unittest.TestCase):
    def test_constants_match_agents_md(self):
        self.assertEqual(MAX_EPISODES, 2000)
        self.assertEqual(MAX_MOVES_PER_EPISODE, 100)
        self.assertEqual(CONSECUTIVE_SUCCESSES_TO_STOP, 100)

    def test_train_respects_max_episodes_and_collects_stats(self):
        maze = Maze(seed=20)
        maze.generate()

        result = train(
            maze,
            max_episodes=5,
            max_moves_per_episode=10,
            consecutive_successes_to_stop=100,
            seed=20,
        )

        self.assertEqual(result["episodes_executed"], 5)
        self.assertEqual(len(result["episodes"]), 5)
        self.assertEqual(len(result["episode_rewards"]), 5)
        self.assertEqual(len(result["episode_moves"]), 5)
        self.assertEqual(len(result["episode_successes"]), 5)
        self.assertEqual(len(result["epsilon_history"]), 5)
        self.assertEqual(len(result["evaluation_successes"]), 5)
        self.assertEqual(len(result["consecutive_successes_history"]), 5)
        self.assertFalse(result["solved"])
        self.assertEqual(result["stop_reason"], "max_episodes")
        self.assertTrue(result["reached_max_episodes"])

        # episode record fields
        ep = result["episodes"][0]
        for key in [
            "episode",
            "success",
            "moves",
            "total_reward",
            "epsilon_after_episode",
            "consecutive_successes",
            "evaluation_success",
            "evaluation_moves",
            "evaluation_total_reward",
        ]:
            self.assertIn(key, ep)

    def test_epsilon_decays_during_training_and_respects_min(self):
        maze = Maze(seed=21)
        maze.generate()
        result = train(maze, max_episodes=10, max_moves_per_episode=5, consecutive_successes_to_stop=100, seed=21)

        eps = result["epsilon_history"]
        self.assertEqual(len(eps), 10)
        # should decrease from initial 1.0
        self.assertLess(eps[0], 1.0)
        self.assertLessEqual(eps[-1], eps[0])
        for value in eps:
            self.assertGreaterEqual(value, 0.01)
            self.assertLessEqual(value, 1.0)
        # final epsilon matches agent
        self.assertAlmostEqual(result["final_epsilon"], result["agent"].epsilon)

    def test_new_training_creates_new_q_table(self):
        maze = Maze(seed=22)
        maze.generate()

        r1 = train(maze, max_episodes=3, max_moves_per_episode=10, consecutive_successes_to_stop=100, seed=1)
        r2 = train(maze, max_episodes=3, max_moves_per_episode=10, consecutive_successes_to_stop=100, seed=2)

        # different agent objects / different q tables
        self.assertIsNot(r1["agent"], r2["agent"])
        # both are fresh trainings (not same object) and q tables exist
        self.assertEqual(r1["agent"].q_table.shape, (10, 10, 4))
        self.assertEqual(r2["agent"].q_table.shape, (10, 10, 4))
        # ensure second run started from zero-knowledge agent (train() creates new agent)
        # we verify by checking r2 agent is not r1 agent and train() returns the agent it created

    def test_same_training_keeps_q_table_across_episodes(self):
        maze = Maze(seed=23)
        maze.generate()
        result = train(maze, max_episodes=5, max_moves_per_episode=15, consecutive_successes_to_stop=100, seed=23)
        agent = result["agent"]
        # After training, table should have changed from zeros (learning happened)
        self.assertFalse(np.all(agent.q_table == 0.0))
        # And it's the same agent object returned
        self.assertIsInstance(agent, QLearningAgent)

    def test_new_maze_training_does_not_reuse_previous_q(self):
        maze1 = Maze(seed=30)
        maze1.generate()
        r1 = train(maze1, max_episodes=5, max_moves_per_episode=10, consecutive_successes_to_stop=100, seed=30)
        learned_q = r1["agent"].q_table.copy()
        self.assertFalse(np.all(learned_q == 0.0))

        maze2 = Maze(seed=31)
        maze2.generate()
        # Patch run_episode to observe agent state at first training call
        observed = {}

        real_run_episode = run_episode

        def spy_run_episode(agent, maze, max_moves=100, learn=True, greedy=False):
            if "first_q" not in observed:
                observed["first_q"] = agent.q_table.copy()
                observed["first_epsilon"] = agent.epsilon
            return real_run_episode(agent, maze, max_moves=max_moves, learn=learn, greedy=greedy)

        with patch("training.run_episode", side_effect=spy_run_episode):
            r2 = train(maze2, max_episodes=2, max_moves_per_episode=5, consecutive_successes_to_stop=100, seed=99)

        # At the start of second training, q-table must be all zeros and epsilon reset
        self.assertTrue(np.array_equal(observed["first_q"], np.zeros((10, 10, 4))))
        self.assertEqual(observed["first_epsilon"], 1.0)
        self.assertIsNot(r1["agent"], r2["agent"])


class TestStopConditions(unittest.TestCase):
    def test_stops_after_100_consecutive_greedy_successes(self):
        maze = Maze(seed=40)
        maze.generate()

        train_result = {
            "success": False,
            "moves": 100,
            "total_reward": -100.0,
            "reached_goal": False,
        }
        eval_fail = {
            "success": False,
            "moves": 100,
            "total_reward": -100.0,
            "reached_goal": False,
        }
        eval_success = {
            "success": True,
            "moves": 10,
            "total_reward": 90.0,
            "reached_goal": True,
        }

        # Sequence: 2 fails, then many successes
        eval_results = [eval_fail, eval_fail] + [eval_success] * 150

        with patch("training.run_episode", return_value=train_result) as mock_train_ep, patch(
            "training.evaluate_greedy", side_effect=eval_results
        ) as mock_eval:
            result = train(maze, max_episodes=2000, max_moves_per_episode=100, consecutive_successes_to_stop=100, seed=1)

        # 2 failed evals reset counter, then 100 consecutive successes => stop at episode 102
        self.assertTrue(result["solved"])
        self.assertEqual(result["stop_reason"], "consecutive_greedy_successes")
        self.assertEqual(result["episodes_executed"], 102)
        self.assertEqual(result["consecutive_successes"], 100)
        self.assertEqual(mock_train_ep.call_count, 102)
        self.assertEqual(mock_eval.call_count, 102)
        self.assertFalse(result["reached_max_episodes"])

    def test_counter_resets_on_failure(self):
        maze = Maze(seed=41)
        maze.generate()

        train_result = {"success": False, "moves": 10, "total_reward": -10.0, "reached_goal": False}
        ok = {"success": True, "moves": 5, "total_reward": 95.0, "reached_goal": True}
        bad = {"success": False, "moves": 10, "total_reward": -10.0, "reached_goal": False}

        # 3 successes, fail, 2 successes, fail ... never reaches 5
        eval_results = [ok, ok, ok, bad, ok, ok, bad, ok, bad, bad]

        with patch("training.run_episode", return_value=train_result), patch(
            "training.evaluate_greedy", side_effect=eval_results
        ):
            result = train(maze, max_episodes=10, max_moves_per_episode=10, consecutive_successes_to_stop=5, seed=1)

        self.assertFalse(result["solved"])
        self.assertEqual(result["episodes_executed"], 10)
        self.assertEqual(result["consecutive_successes_history"], [1, 2, 3, 0, 1, 2, 0, 1, 0, 0])
        self.assertEqual(result["stop_reason"], "max_episodes")

    def test_max_episodes_reached(self):
        maze = Maze(seed=42)
        maze.generate()
        train_result = {"success": False, "moves": 100, "total_reward": -100.0, "reached_goal": False}
        eval_fail = {"success": False, "moves": 100, "total_reward": -100.0, "reached_goal": False}

        with patch("training.run_episode", return_value=train_result), patch(
            "training.evaluate_greedy", return_value=eval_fail
        ):
            result = train(maze, max_episodes=2000, max_moves_per_episode=100, consecutive_successes_to_stop=100, seed=1)

        self.assertEqual(result["episodes_executed"], 2000)
        self.assertFalse(result["solved"])
        self.assertTrue(result["reached_max_episodes"])
        self.assertEqual(result["stop_reason"], "max_episodes")


class TestProvidedAgent(unittest.TestCase):
    def test_train_uses_provided_agent_and_updates_its_q_table(self):
        maze = Maze(seed=50)
        maze.generate()
        agent = QLearningAgent(seed=50)

        result = train(
            maze,
            max_episodes=3,
            max_moves_per_episode=10,
            consecutive_successes_to_stop=100,
            agent=agent,
        )

        self.assertIs(result["agent"], agent)
        self.assertEqual(len(result["episodes"]), 3)
        self.assertFalse(np.all(agent.q_table == 0.0))

    def test_train_rejects_agent_with_wrong_dimensions(self):
        maze = Maze(seed=51)
        maze.generate()
        agent = QLearningAgent(rows=5, cols=5)

        with self.assertRaises(ValueError):
            train(maze, max_episodes=1, agent=agent)


class TestTrainingIntegration(unittest.TestCase):
    def test_training_runs_on_real_maze(self):
        """Integración real (corta) para verificar interacción maze-agent-training."""
        maze = Maze(seed=7)
        maze.generate()
        result = train(maze, max_episodes=20, max_moves_per_episode=50, consecutive_successes_to_stop=100, seed=7)

        self.assertEqual(result["episodes_executed"], 20)
        self.assertIs(result["maze"], maze)
        self.assertIsInstance(result["agent"], QLearningAgent)
        # Q table should have been updated during training
        self.assertFalse(np.all(result["agent"].q_table == 0.0))
        # epsilon decayed
        self.assertLess(result["final_epsilon"], 1.0)
        # stats consistent
        self.assertEqual(len(result["episodes"]), 20)
        self.assertEqual(result["successful_training_episodes"], sum(result["episode_successes"]))
        # moves/rewards are numbers
        self.assertTrue(all(isinstance(m, int) and m >= 1 for m in result["episode_moves"]))
        self.assertTrue(all(isinstance(r, float) for r in result["episode_rewards"]))


class TestTrainingEdgeCasesAndConvergence(unittest.TestCase):
    def test_run_episode_zero_max_moves(self):
        maze = Maze(seed=1)
        maze.generate()
        agent = QLearningAgent(seed=1)
        before = agent.q_table.copy()

        res = run_episode(agent, maze, max_moves=0, learn=True, greedy=False)
        self.assertFalse(res["success"])
        self.assertFalse(res["reached_goal"])
        self.assertEqual(res["moves"], 0)
        self.assertEqual(res["total_reward"], 0.0)
        self.assertTrue(np.array_equal(before, agent.q_table))

    def test_run_episode_reaches_adjacent_goal_in_one_move(self):
        maze = Maze(seed=0)
        maze.grid.fill(1)  # WALL
        maze.grid[0, 0] = 0  # PATH
        maze.grid[0, 1] = 0  # PATH
        maze.start = (0, 0)
        maze.goal = (0, 1)

        agent = QLearningAgent(epsilon=0.0, seed=0)
        res = run_episode(agent, maze, max_moves=100, learn=True, greedy=False)

        self.assertTrue(res["success"])
        self.assertTrue(res["reached_goal"])
        self.assertEqual(res["moves"], 1)
        self.assertEqual(res["total_reward"], 100.0)

    def test_run_episode_greedy_ignores_high_epsilon(self):
        maze = Maze(seed=0)
        maze.grid.fill(1)
        # Camino lineal: (0,0) -> (0,1) -> (0,2)
        maze.grid[0, 0] = 0
        maze.grid[0, 1] = 0
        maze.grid[0, 2] = 0
        maze.start = (0, 0)
        maze.goal = (0, 2)

        agent = QLearningAgent(epsilon=1.0, seed=0)
        # RIGHT = 3
        agent.set_q_value((0, 0), 3, 10.0)
        agent.set_q_value((0, 1), 3, 10.0)

        res = run_episode(agent, maze, max_moves=10, learn=False, greedy=True)
        self.assertTrue(res["success"])
        self.assertEqual(res["moves"], 2)
        self.assertEqual(res["total_reward"], -1.0 + 100.0)

    def test_train_zero_episodes_returns_empty_stats(self):
        maze = Maze(seed=10)
        maze.generate()
        result = train(maze, max_episodes=0, seed=10)

        self.assertEqual(result["episodes_executed"], 0)
        self.assertEqual(result["episodes"], [])
        self.assertEqual(result["episode_rewards"], [])
        self.assertEqual(result["episode_moves"], [])
        self.assertEqual(result["episode_successes"], [])
        self.assertEqual(result["epsilon_history"], [])
        self.assertEqual(result["evaluation_successes"], [])
        self.assertEqual(result["consecutive_successes_history"], [])
        self.assertEqual(result["consecutive_successes"], 0)
        self.assertEqual(result["successful_training_episodes"], 0)
        self.assertFalse(result["solved"])
        self.assertEqual(result["stop_reason"], "max_episodes")
        self.assertTrue(result["reached_max_episodes"])
        self.assertEqual(result["final_epsilon"], 1.0)

    def test_train_is_reproducible_with_same_seed(self):
        maze = Maze(seed=15)
        maze.generate()

        r1 = train(maze, max_episodes=25, max_moves_per_episode=40, seed=99)
        r2 = train(maze, max_episodes=25, max_moves_per_episode=40, seed=99)

        self.assertEqual(r1["episodes_executed"], r2["episodes_executed"])
        self.assertEqual(r1["episode_rewards"], r2["episode_rewards"])
        self.assertEqual(r1["episode_moves"], r2["episode_moves"])
        self.assertEqual(r1["epsilon_history"], r2["epsilon_history"])
        self.assertTrue(np.array_equal(r1["agent"].q_table, r2["agent"].q_table))

    def test_train_episode_numbering_and_epsilon_schedule(self):
        maze = Maze(seed=16)
        maze.generate()
        result = train(maze, max_episodes=15, max_moves_per_episode=10, seed=16)

        for idx, record in enumerate(result["episodes"], start=1):
            self.assertEqual(record["episode"], idx)
            expected_eps = max(0.01, 1.0 * (0.995 ** idx))
            self.assertAlmostEqual(record["epsilon_after_episode"], expected_eps, places=10)

    def test_solved_on_exact_last_episode_marks_reached_max_episodes_false(self):
        maze = Maze(seed=17)
        maze.generate()
        ok = {"success": True, "moves": 5, "total_reward": 95.0, "reached_goal": True}
        with patch("training.run_episode", return_value=ok), patch(
            "training.evaluate_greedy", return_value=ok
        ):
            result = train(
                maze,
                max_episodes=5,
                max_moves_per_episode=10,
                consecutive_successes_to_stop=5,
                seed=1,
            )

        self.assertTrue(result["solved"])
        self.assertEqual(result["episodes_executed"], 5)
        self.assertEqual(result["stop_reason"], "consecutive_greedy_successes")
        self.assertFalse(result["reached_max_episodes"])

    def test_rejects_agent_with_only_rows_or_only_cols_mismatch(self):
        maze = Maze(seed=18)
        maze.generate()
        with self.assertRaises(ValueError):
            train(maze, max_episodes=1, agent=QLearningAgent(rows=9, cols=10))
        with self.assertRaises(ValueError):
            train(maze, max_episodes=1, agent=QLearningAgent(rows=10, cols=9))

    def test_real_convergence_on_generated_maze(self):
        """Entrenamiento real completo sobre un laberinto 10x10 debe converger."""
        maze = Maze(seed=3)
        maze.generate()
        result = train(maze, seed=3)

        self.assertTrue(result["solved"])
        self.assertEqual(result["stop_reason"], "consecutive_greedy_successes")
        self.assertEqual(result["consecutive_successes"], CONSECUTIVE_SUCCESSES_TO_STOP)
        self.assertLessEqual(result["episodes_executed"], MAX_EPISODES)

        eval_res = evaluate_greedy(result["agent"], maze)
        self.assertTrue(eval_res["success"])
        self.assertGreater(eval_res["total_reward"], 0.0)


if __name__ == "__main__":
    unittest.main()
