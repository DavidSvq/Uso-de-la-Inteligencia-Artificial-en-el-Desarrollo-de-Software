"""Punto de entrada de la aplicación Maze RL.

Este módulo actúa como raíz de composición: crea el laberinto, el agente y la
interfaz gráfica, y cede el control al bucle principal de Pygame. La lógica de
generación, aprendizaje, entrenamiento y visualización permanece en sus
módulos correspondientes (``maze.py``, ``agent.py``, ``training.py`` y
``visualization.py``).
"""

from agent import QLearningAgent
from maze import Maze
from visualization import MazeApp


def create_maze(seed=None):
    """Crea y genera un laberinto válido.

    Args:
        seed: Semilla opcional para reproducir el mismo laberinto en pruebas.

    Returns:
        Maze: Laberinto generado y validado.
    """
    maze = Maze(seed=seed)
    maze.generate()
    return maze


def create_agent(seed=None):
    """Crea un agente Q-Learning con su tabla Q vacía.

    Args:
        seed: Semilla opcional para el generador aleatorio del agente.

    Returns:
        QLearningAgent: Agente sin conocimiento previo.
    """
    return QLearningAgent(seed=seed)


def create_application(maze=None, agent=None):
    """Construye la aplicación gráfica con el laberinto y el agente indicados.

    Si no se proporcionan, se crean un laberinto y un agente nuevos. La
    comprobación de que ambos componentes son compatibles se realiza en
    ``MazeApp``.

    Args:
        maze: Laberinto ya generado. Si es ``None``, se genera uno nuevo.
        agent: Agente ya creado. Si es ``None``, se crea uno nuevo.

    Returns:
        MazeApp: Aplicación lista para ejecutarse.
    """
    if maze is None:
        maze = create_maze()
    if agent is None:
        agent = create_agent()
    return MazeApp(maze=maze, agent=agent)


def main():
    """Inicia la aplicación y devuelve el código de salida.

    El cierre ordenado de Pygame lo realiza la propia aplicación al finalizar
    su bucle principal.
    """
    app = create_application()
    app.run()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
