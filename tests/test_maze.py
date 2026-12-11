"""Pruebas unitarias exhaustivas para el entorno y generador de laberintos (maze.py).

Cubre constantes, inicialización, generación Recursive Backtracking, conectividad,
movimientos, consultas de límites/celdas, validación y representación ASCII.
"""

from collections import deque
import unittest

import numpy as np

from maze import (
    ACTION_DELTAS,
    ACTION_NAMES,
    COLS,
    DOWN,
    LEFT,
    PATH,
    RIGHT,
    ROWS,
    UP,
    WALL,
    Maze,
)


def make_open_maze(seed=0):
    """Crea un Maze 10x10 con todas las celdas transitables para pruebas controladas."""
    maze = Maze(seed=seed)
    maze.grid.fill(PATH)
    maze.start = (0, 0)
    maze.goal = (8, 8)
    return maze


class TestMazeConstants(unittest.TestCase):
    def test_fixed_dimensions_match_specification(self):
        self.assertEqual(ROWS, 10)
        self.assertEqual(COLS, 10)

    def test_cell_value_constants(self):
        self.assertEqual(PATH, 0)
        self.assertEqual(WALL, 1)
        self.assertNotEqual(PATH, WALL)

    def test_action_constants_and_mappings(self):
        self.assertEqual(UP, 0)
        self.assertEqual(DOWN, 1)
        self.assertEqual(LEFT, 2)
        self.assertEqual(RIGHT, 3)
        self.assertEqual(
            ACTION_NAMES,
            {UP: "up", DOWN: "down", LEFT: "left", RIGHT: "right"},
        )
        self.assertEqual(
            ACTION_DELTAS,
            {UP: (-1, 0), DOWN: (1, 0), LEFT: (0, -1), RIGHT: (0, 1)},
        )


class TestMazeInitialization(unittest.TestCase):
    def test_default_initialization_state(self):
        maze = Maze()
        self.assertEqual(maze.rows, 10)
        self.assertEqual(maze.cols, 10)
        self.assertEqual(maze.grid.shape, (10, 10))
        self.assertEqual(maze.grid.dtype, np.int8)
        self.assertTrue(np.all(maze.grid == WALL))
        self.assertEqual(maze.start, (0, 0))
        self.assertEqual(maze.goal, (8, 8))

    def test_rejects_invalid_dimensions(self):
        invalid_dims = [
            (5, 5),
            (10, 5),
            (5, 10),
            (11, 10),
            (10, 11),
            (0, 0),
            (-10, 10),
            (10, -10),
            (1, 1),
        ]
        for rows, cols in invalid_dims:
            with self.subTest(rows=rows, cols=cols):
                with self.assertRaises(ValueError):
                    Maze(rows=rows, cols=cols)

    def test_seed_reproducibility(self):
        m1 = Maze(seed=12345)
        m2 = Maze(seed=12345)
        m1.generate()
        m2.generate()

        self.assertTrue(np.array_equal(m1.grid, m2.grid))
        self.assertEqual(m1.start, m2.start)
        self.assertEqual(m1.goal, m2.goal)

    def test_different_seeds_generate_different_mazes(self):
        grids = []
        for seed in range(10):
            maze = Maze(seed=seed)
            maze.generate()
            grids.append(maze.grid.tobytes())
        # Con 10 semillas distintas debe haber múltiples laberintos distintos.
        self.assertGreater(len(set(grids)), 1)


class TestMazeGeneration(unittest.TestCase):
    def test_generate_returns_grid_and_validates(self):
        maze = Maze(seed=42)
        returned = maze.generate()
        self.assertIs(returned, maze.grid)
        info = maze.validate()
        self.assertTrue(info["ok"])
        self.assertEqual(info["rows"], ROWS)
        self.assertEqual(info["cols"], COLS)
        self.assertEqual(info["start"], maze.start)
        self.assertEqual(info["goal"], maze.goal)
        self.assertEqual(info["path_cells"] + info["wall_cells"], ROWS * COLS)

    def test_multiple_generations_on_same_instance(self):
        maze = Maze(seed=7)
        first_grid = maze.generate().copy()
        second_grid = maze.generate().copy()

        self.assertTrue(maze.validate()["ok"])
        self.assertTrue(maze.has_path())
        self.assertFalse(np.array_equal(first_grid, second_grid))

    def test_stress_100_random_mazes_are_valid_and_solvable(self):
        """Verifica en 100 semillas distintas que todo laberinto generado es válido y resoluble."""
        for seed in range(100):
            with self.subTest(seed=seed):
                maze = Maze(seed=seed)
                maze.generate()

                self.assertEqual(maze.grid.shape, (ROWS, COLS))
                self.assertTrue(set(np.unique(maze.grid).tolist()).issubset({PATH, WALL}))
                self.assertTrue(maze.in_bounds(maze.start))
                self.assertTrue(maze.in_bounds(maze.goal))
                self.assertNotEqual(maze.start, maze.goal)
                self.assertTrue(maze.is_walkable(maze.start))
                self.assertTrue(maze.is_walkable(maze.goal))
                self.assertTrue(maze.has_path())

                info = maze.validate()
                self.assertTrue(info["ok"])
                self.assertGreater(info["path_cells"], 1)
                self.assertGreater(info["wall_cells"], 0)
                self.assertEqual(info["path_cells"] + info["wall_cells"], 100)

    def test_all_path_cells_are_connected_to_start(self):
        """Recursive Backtracking genera un único componente conexo de caminos."""
        for seed in (0, 1, 17, 42, 99):
            with self.subTest(seed=seed):
                maze = Maze(seed=seed)
                maze.generate()

                visited = {maze.start}
                queue = deque([maze.start])
                while queue:
                    current = queue.popleft()
                    for nxt in maze.get_valid_moves(current):
                        if nxt not in visited:
                            visited.add(nxt)
                            queue.append(nxt)

                all_paths = {
                    (r, c)
                    for r in range(ROWS)
                    for c in range(COLS)
                    if maze.grid[r, c] == PATH
                }
                self.assertEqual(visited, all_paths)

    def test_ensure_position_is_path_out_of_bounds_raises(self):
        maze = Maze(seed=1)
        maze.generate()
        with self.assertRaises(ValueError):
            maze._ensure_position_is_path((-1, 0))
        with self.assertRaises(ValueError):
            maze._ensure_position_is_path((10, 10))

    def test_ensure_position_is_path_connects_isolated_wall(self):
        maze = Maze(seed=1)
        # Solo (0, 0) es camino; el resto son muros.
        maze.grid.fill(WALL)
        maze.grid[0, 0] = PATH

        # (0, 4) está rodeado de muros, pero en la misma fila que (0, 0).
        maze._ensure_position_is_path((0, 4))
        self.assertTrue(maze.is_walkable((0, 4)))
        self.assertTrue(maze.has_path((0, 0), (0, 4)))

    def test_ensure_position_is_path_connects_adjacent_wall(self):
        maze = Maze(seed=1)
        maze.grid.fill(WALL)
        maze.grid[0, 0] = PATH

        maze._ensure_position_is_path((0, 1))
        self.assertTrue(maze.is_walkable((0, 1)))
        self.assertTrue(maze.has_path((0, 0), (0, 1)))

    def test_ensure_position_is_path_noop_if_already_path(self):
        maze = Maze(seed=1)
        maze.generate()
        before = maze.grid.copy()
        maze._ensure_position_is_path(maze.start)
        self.assertTrue(np.array_equal(before, maze.grid))


class TestMazeQueriesAndBounds(unittest.TestCase):
    def setUp(self):
        self.maze = Maze(seed=42)
        self.maze.generate()

    def test_in_bounds_corners_and_outside(self):
        for pos in ((0, 0), (0, 9), (9, 0), (9, 9), (5, 5)):
            self.assertTrue(self.maze.in_bounds(pos))

        for pos in ((-1, 0), (0, -1), (10, 0), (0, 10), (-1, -1), (10, 10), (100, 5)):
            self.assertFalse(self.maze.in_bounds(pos))

    def test_is_path_and_is_wall_are_mutually_exclusive_in_bounds(self):
        for r in range(ROWS):
            for c in range(COLS):
                is_p = self.maze.is_path(r, c)
                is_w = self.maze.is_wall(r, c)
                self.assertNotEqual(is_p, is_w)
                self.assertEqual(self.maze.is_walkable((r, c)), is_p)

    def test_is_path_is_wall_is_walkable_out_of_bounds_return_false(self):
        for r, c in ((-1, 0), (0, -1), (10, 0), (0, 10)):
            self.assertFalse(self.maze.is_path(r, c))
            self.assertFalse(self.maze.is_wall(r, c))
            self.assertFalse(self.maze.is_walkable((r, c)))


class TestMazeActionsAndMovement(unittest.TestCase):
    def test_get_valid_actions_on_open_center_and_corners(self):
        maze = make_open_maze()

        self.assertEqual(set(maze.get_valid_actions((5, 5))), {UP, DOWN, LEFT, RIGHT})
        self.assertEqual(set(maze.get_valid_actions((0, 0))), {DOWN, RIGHT})
        self.assertEqual(set(maze.get_valid_actions((0, 9))), {DOWN, LEFT})
        self.assertEqual(set(maze.get_valid_actions((9, 0))), {UP, RIGHT})
        self.assertEqual(set(maze.get_valid_actions((9, 9))), {UP, LEFT})

    def test_get_valid_actions_when_surrounded_by_walls(self):
        maze = Maze(seed=0)
        maze.grid.fill(WALL)
        maze.grid[4, 4] = PATH
        self.assertEqual(maze.get_valid_actions((4, 4)), [])
        self.assertEqual(maze.get_valid_moves((4, 4)), [])

    def test_get_valid_actions_raises_on_wall_or_out_of_bounds(self):
        maze = Maze(seed=0)
        maze.grid.fill(WALL)
        with self.assertRaises(ValueError):
            maze.get_valid_actions((0, 0))
        with self.assertRaises(ValueError):
            maze.get_valid_actions((-1, 0))
        with self.assertRaises(ValueError):
            maze.get_valid_actions((10, 0))

    def test_get_valid_moves_matches_get_valid_actions(self):
        maze = Maze(seed=42)
        maze.generate()
        for r in range(ROWS):
            for c in range(COLS):
                if not maze.is_walkable((r, c)):
                    continue
                actions = maze.get_valid_actions((r, c))
                moves = maze.get_valid_moves((r, c))
                expected = [
                    (r + ACTION_DELTAS[a][0], c + ACTION_DELTAS[a][1])
                    for a in actions
                ]
                self.assertEqual(moves, expected)

    def test_can_move_handles_valid_invalid_and_unknown_inputs(self):
        maze = make_open_maze()
        maze.grid[4, 5] = WALL  # muro arriba de (5, 5)

        self.assertFalse(maze.can_move((5, 5), UP))
        self.assertTrue(maze.can_move((5, 5), DOWN))
        self.assertTrue(maze.can_move((5, 5), LEFT))
        self.assertTrue(maze.can_move((5, 5), RIGHT))

        # Límites exteriores
        self.assertFalse(maze.can_move((0, 0), UP))
        self.assertFalse(maze.can_move((0, 0), LEFT))

        # Acciones desconocidas o posiciones inválidas
        self.assertFalse(maze.can_move((5, 5), -1))
        self.assertFalse(maze.can_move((5, 5), 4))
        self.assertFalse(maze.can_move((5, 5), None))
        self.assertFalse(maze.can_move((-1, 0), DOWN))
        self.assertFalse(maze.can_move((4, 5), DOWN))  # origen es muro

    def test_move_all_four_directions_on_open_grid(self):
        maze = make_open_maze()
        self.assertEqual(maze.move((5, 5), UP), (4, 5))
        self.assertEqual(maze.move((5, 5), DOWN), (6, 5))
        self.assertEqual(maze.move((5, 5), LEFT), (5, 4))
        self.assertEqual(maze.move((5, 5), RIGHT), (5, 6))

    def test_move_into_wall_or_boundary_stays_in_place(self):
        maze = make_open_maze()
        maze.grid[5, 6] = WALL
        grid_before = maze.grid.copy()

        # Choque con muro
        self.assertEqual(maze.move((5, 5), RIGHT), (5, 5))
        # Choque con bordes
        self.assertEqual(maze.move((0, 0), UP), (0, 0))
        self.assertEqual(maze.move((0, 0), LEFT), (0, 0))
        self.assertEqual(maze.move((9, 9), DOWN), (9, 9))
        self.assertEqual(maze.move((9, 9), RIGHT), (9, 9))

        # move() no modifica el laberinto
        self.assertTrue(np.array_equal(grid_before, maze.grid))

    def test_move_raises_on_invalid_action_or_origin(self):
        maze = make_open_maze()
        maze.grid[2, 2] = WALL

        with self.assertRaises(ValueError):
            maze.move((0, 0), 99)
        with self.assertRaises(ValueError):
            maze.move((0, 0), -1)
        with self.assertRaises(ValueError):
            maze.move((-1, 0), DOWN)
        with self.assertRaises(ValueError):
            maze.move((10, 0), UP)
        with self.assertRaises(ValueError):
            maze.move((2, 2), RIGHT)

    def test_step_reports_valid_move_wall_hit_and_goal_reached(self):
        maze = make_open_maze()
        maze.goal = (0, 2)
        maze.grid[1, 0] = WALL

        # Movimiento válido sin meta
        res_move = maze.step((0, 0), RIGHT)
        self.assertEqual(
            res_move,
            {"position": (0, 1), "moved": True, "hit_wall": False, "reached_goal": False},
        )

        # Choque con muro
        res_wall = maze.step((0, 0), DOWN)
        self.assertEqual(
            res_wall,
            {"position": (0, 0), "moved": False, "hit_wall": True, "reached_goal": False},
        )

        # Choque con borde
        res_border = maze.step((0, 0), UP)
        self.assertEqual(
            res_border,
            {"position": (0, 0), "moved": False, "hit_wall": True, "reached_goal": False},
        )

        # Alcanzar la meta
        res_goal = maze.step((0, 1), RIGHT)
        self.assertEqual(
            res_goal,
            {"position": (0, 2), "moved": True, "hit_wall": False, "reached_goal": True},
        )


class TestMazeHasPathAndValidation(unittest.TestCase):
    def test_has_path_same_start_and_goal(self):
        maze = make_open_maze()
        self.assertTrue(maze.has_path((3, 3), (3, 3)))
        maze.grid[3, 3] = WALL
        self.assertFalse(maze.has_path((3, 3), (3, 3)))

    def test_has_path_returns_false_when_disconnected(self):
        maze = make_open_maze()
        # Muro vertical completo en la columna 5 que separa (0, 0) de (8, 8)
        maze.grid[:, 5] = WALL
        self.assertFalse(maze.has_path((0, 0), (8, 8)))
        self.assertTrue(maze.has_path((0, 0), (9, 4)))

    def test_has_path_returns_false_for_out_of_bounds_or_walls(self):
        maze = make_open_maze()
        self.assertFalse(maze.has_path((-1, 0), (8, 8)))
        self.assertFalse(maze.has_path((0, 0), (10, 10)))

    def test_validate_detects_all_invalid_conditions(self):
        # 1) Forma incorrecta
        maze = make_open_maze()
        maze.grid = np.zeros((5, 5), dtype=np.int8)
        with self.assertRaises(ValueError):
            maze.validate()

        # 2) Valores de celda inválidos
        maze = make_open_maze()
        maze.grid[0, 1] = 2
        with self.assertRaises(ValueError):
            maze.validate()

        # 3) Start fuera de límites
        maze = make_open_maze()
        maze.start = (-1, 0)
        with self.assertRaises(ValueError):
            maze.validate()

        # 4) Goal fuera de límites
        maze = make_open_maze()
        maze.goal = (10, 10)
        with self.assertRaises(ValueError):
            maze.validate()

        # 5) Start sobre muro
        maze = make_open_maze()
        maze.grid[maze.start] = WALL
        with self.assertRaises(ValueError):
            maze.validate()

        # 6) Goal sobre muro
        maze = make_open_maze()
        maze.grid[maze.goal] = WALL
        with self.assertRaises(ValueError):
            maze.validate()

        # 7) Sin camino entre start y goal
        maze = make_open_maze()
        maze.grid[:, 4] = WALL
        with self.assertRaises(ValueError):
            maze.validate()


class TestMazeToAscii(unittest.TestCase):
    def test_to_ascii_with_start_and_goal_markers(self):
        maze = Maze(seed=42)
        maze.generate()
        ascii_str = maze.to_ascii(show_start_goal=True)
        lines = ascii_str.splitlines()

        self.assertEqual(len(lines), ROWS + 2)
        self.assertEqual(lines[0], "+" + "-" * COLS + "+")
        self.assertEqual(lines[-1], "+" + "-" * COLS + "+")
        for line in lines[1:-1]:
            self.assertEqual(len(line), COLS + 2)
            self.assertTrue(line.startswith("|") and line.endswith("|"))
        self.assertEqual(ascii_str.count("S"), 1)
        self.assertEqual(ascii_str.count("G"), 1)

    def test_to_ascii_without_start_and_goal_markers(self):
        maze = Maze(seed=42)
        maze.generate()
        ascii_str = maze.to_ascii(show_start_goal=False)
        self.assertNotIn("S", ascii_str)
        self.assertNotIn("G", ascii_str)
        allowed = set("+-|# \n")
        self.assertTrue(set(ascii_str).issubset(allowed))


if __name__ == "__main__":
    unittest.main()
