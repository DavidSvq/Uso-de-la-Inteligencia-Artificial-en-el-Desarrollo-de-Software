"""Lógica de entrenamiento del agente Q-Learning (Fase 5).

Este módulo orquesta episodios de entrenamiento sobre un laberinto y
recopila estadísticas. No implementa GUI ni visualización.

Responsabilidades:
- Ejecutar episodios de entrenamiento (selección ε-greedy, actualización Q).
- Evaluar el aprendizaje mediante explotación (sin exploración ni actualización).
- Controlar criterios de parada (máx. episodios / 100 éxitos consecutivos).
- Recopilar estadísticas para su uso posterior en la interfaz.

Parámetros aprobados (AGENTS.md): 2000 episodios máx., 100 movimientos máx.
por episodio, 100 episodios consecutivos resueltos para parada anticipada.
"""

from agent import QLearningAgent

# Parámetros de entrenamiento aprobados (AGENTS.md, secciones 5.4 y 5.6)
MAX_EPISODES = 2000
MAX_MOVES_PER_EPISODE = 100
CONSECUTIVE_SUCCESSES_TO_STOP = 100


def run_episode(agent, maze, max_moves=MAX_MOVES_PER_EPISODE, learn=True, greedy=False):
    """Ejecuta un episodio en el entorno.

    El episodio comienza en la posición inicial del laberinto y termina al
    alcanzar la meta o al agotar el número máximo de movimientos.

    Args:
        agent: Instancia de QLearningAgent.
        maze: Instancia de Maze.
        max_moves: Límite de movimientos del episodio.
        learn: Si True, actualiza la tabla Q tras cada transición.
        greedy: Si True, selecciona acciones solo por explotación (sin ε).

    Returns:
        dict: Resumen del episodio con claves:
            - success (bool): True si alcanzó la meta.
            - moves (int): Movimientos realizados.
            - total_reward (float): Recompensa acumulada.
            - reached_goal (bool): Igual que success.
    """
    state = maze.start
    total_reward = 0.0
    moves = 0
    reached_goal = False

    for _ in range(max_moves):
        action = agent.select_action(state, maze, greedy_only=greedy)
        step_result = maze.step(state, action)
        reward = agent.calculate_reward(
            moved=step_result["moved"],
            hit_wall=step_result["hit_wall"],
            reached_goal=step_result["reached_goal"],
        )

        if learn:
            agent.update_q(
                state=state,
                action=action,
                reward=reward,
                next_state=step_result["position"],
                done=step_result["reached_goal"],
            )

        moves += 1
        total_reward += reward
        state = step_result["position"]

        if step_result["reached_goal"]:
            reached_goal = True
            break

    return {
        "success": reached_goal,
        "moves": moves,
        "total_reward": total_reward,
        "reached_goal": reached_goal,
    }


def evaluate_greedy(agent, maze, max_moves=MAX_MOVES_PER_EPISODE):
    """Evalúa al agente usando solo explotación (sin aprendizaje).

    Esta comprobación no modifica la tabla Q ni los parámetros del agente
    (incluida epsilon). Sirve para medir si el agente ha aprendido una
    política válida sin depender de exploración aleatoria.

    Args:
        agent: Instancia de QLearningAgent.
        maze: Instancia de Maze.
        max_moves: Límite de movimientos para la evaluación.

    Returns:
        dict: Resumen de la evaluación (mismo formato que run_episode).
    """
    return run_episode(agent, maze, max_moves=max_moves, learn=False, greedy=True)


def train(
    maze,
    max_episodes=MAX_EPISODES,
    max_moves_per_episode=MAX_MOVES_PER_EPISODE,
    consecutive_successes_to_stop=CONSECUTIVE_SUCCESSES_TO_STOP,
    seed=None,
    agent=None,
):
    """Entrena un agente en el laberinto indicado.

    Por defecto crea una tabla Q nueva (agente nuevo) para garantizar que cada
    laberinto se entrena desde cero. La aplicación principal puede pasar el
    agente que ha creado, de modo que el entrenamiento y la interfaz trabajen
    sobre la misma instancia; en ese caso el llamador es responsable de
    entregar un agente recién creado si desea empezar sin conocimiento previo.

    Los episodios del mismo entrenamiento comparten la misma tabla Q.

    Por cada episodio:
    1. Se ejecuta un episodio de entrenamiento (ε-greedy, con actualización Q).
    2. Se actualiza epsilon mediante `agent.decay_epsilon()` (mecanismo del
       agente, sin duplicar lógica).
    3. Se ejecuta una evaluación por explotación (sin actualizar Q ni epsilon).
    4. Se actualiza el contador de éxitos consecutivos según la evaluación.

    El entrenamiento termina cuando:
    - Se alcanza `max_episodes`, o
    - La evaluación por explotación tiene éxito durante
      `consecutive_successes_to_stop` episodios consecutivos.

    Args:
        maze: Instancia de Maze ya generada.
        max_episodes: Número máximo de episodios.
        max_moves_per_episode: Límite de movimientos por episodio.
        consecutive_successes_to_stop: Éxitos consecutivos (evaluación greedy)
            necesarios para parada anticipada.
        seed: Semilla opcional para el agente (reproducibilidad). Solo se usa
            cuando no se proporciona un agente.
        agent: Agente ya creado. Si es ``None``, se crea uno nuevo.

    Returns:
        dict: Estadísticas y resultados del entrenamiento.

    Raises:
        ValueError: Si el agente proporcionado no coincide con el tamaño del
            laberinto.
    """
    if agent is None:
        # Nuevo agente = nueva tabla Q (conocimiento desde cero).
        agent = QLearningAgent(seed=seed)
    elif agent.rows != maze.rows or agent.cols != maze.cols:
        raise ValueError(
            "El agente y el laberinto deben tener las mismas dimensiones: "
            f"agente {agent.rows}x{agent.cols}, laberinto {maze.rows}x{maze.cols}."
        )

    episodes = []
    episode_rewards = []
    episode_moves = []
    episode_successes = []
    epsilon_history = []
    evaluation_successes = []
    consecutive_successes_history = []

    consecutive_successes = 0
    solved = False
    stop_reason = "max_episodes"

    for episode_number in range(1, max_episodes + 1):
        # 1) Episodio de entrenamiento (ε-greedy + aprendizaje).
        train_result = run_episode(
            agent,
            maze,
            max_moves=max_moves_per_episode,
            learn=True,
            greedy=False,
        )

        # 2) Actualizar epsilon usando el mecanismo del agente.
        agent.decay_epsilon()
        epsilon_after_episode = agent.epsilon

        # 3) Evaluación por explotación (sin aprendizaje, sin alterar epsilon/Q).
        eval_result = evaluate_greedy(agent, maze, max_moves=max_moves_per_episode)

        # 4) Contador de éxitos consecutivos basado en la evaluación greedy.
        if eval_result["success"]:
            consecutive_successes += 1
        else:
            consecutive_successes = 0

        episode_record = {
            "episode": episode_number,
            "success": train_result["success"],
            "moves": train_result["moves"],
            "total_reward": train_result["total_reward"],
            "epsilon_after_episode": epsilon_after_episode,
            "consecutive_successes": consecutive_successes,
            "evaluation_success": eval_result["success"],
            "evaluation_moves": eval_result["moves"],
            "evaluation_total_reward": eval_result["total_reward"],
        }
        episodes.append(episode_record)
        episode_rewards.append(train_result["total_reward"])
        episode_moves.append(train_result["moves"])
        episode_successes.append(train_result["success"])
        epsilon_history.append(epsilon_after_episode)
        evaluation_successes.append(eval_result["success"])
        consecutive_successes_history.append(consecutive_successes)

        if consecutive_successes >= consecutive_successes_to_stop:
            solved = True
            stop_reason = "consecutive_greedy_successes"
            break

    episodes_executed = len(episodes)
    successful_training_episodes = sum(1 for s in episode_successes if s)

    return {
        "agent": agent,
        "maze": maze,
        "episodes": episodes,
        "episodes_executed": episodes_executed,
        "max_episodes": max_episodes,
        "max_moves_per_episode": max_moves_per_episode,
        "consecutive_successes_to_stop": consecutive_successes_to_stop,
        "episode_rewards": episode_rewards,
        "episode_moves": episode_moves,
        "episode_successes": episode_successes,
        "epsilon_history": epsilon_history,
        "evaluation_successes": evaluation_successes,
        "consecutive_successes_history": consecutive_successes_history,
        "consecutive_successes": consecutive_successes,
        "successful_training_episodes": successful_training_episodes,
        "solved": solved,
        "stop_reason": stop_reason,
        "reached_max_episodes": episodes_executed >= max_episodes and not solved,
        "final_epsilon": agent.epsilon,
    }
