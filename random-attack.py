"""
COORDINATED ATTACK ~~~ RANDOMIZED VERSION
@author: TheMn
"""
import random
import networkx as nx
import matplotlib.pyplot as plt

def random_attack(number_of_processes, r, link_reliability_factor=5):
    """Simulates a randomized coordinated attack algorithm for achieving consensus.

    This function simulates a distributed system where processes try to reach
    a consensus (agreement) in the presence of random failures. The algorithm
    is a variation of a coordinated attack problem.

    Args:
        number_of_processes (int): The number of processes in the distributed
            system.
        r (int): The number of rounds for the simulation.
        link_reliability_factor (int): The reliability of the links. The chance
            of a link failure is 1/link_reliability_factor.

    Returns:
        bool: True if consensus (agreement) is reached (all processes decide 1),
              and False otherwise.
    """
    values_choice = [1]  # 1/2 chance of 0 decision
    links_choice = [1 for _ in range(link_reliability_factor - 1)] + [0]

    # -------------------------------| Initialization |-------------------------------
    round_count = [0] * number_of_processes
    decision = [None] * number_of_processes
    key = None

    val = []
    level = []
    for i in range(number_of_processes):
        val.append([random.choice(values_choice) if i == j else None for j in range(number_of_processes)])
        level.append([0 if i == j else -1 for j in range(number_of_processes)])

    # -------------------------------| Random Attack Algorithm |-------------------------------
    key = random.randint(1, r - 1)
    has_key = [True] + [False for _ in range(1, number_of_processes)]

    new_key = has_key
    new_val = val
    new_level = level
    while None in decision:
        links = [[random.choice(links_choice) for _ in range(number_of_processes)] for _ in range(number_of_processes)]

        for i in range(number_of_processes):  # sender
            round_count[i] += 1
            for j in range(number_of_processes):  # receiver
                if links[i][j]:
                    if has_key[i]:
                        new_key[j] = True
                    if i != j:
                        for k in range(number_of_processes):
                            if val[i][k] is not None:
                                new_val[j][k] = val[i][k]
                            if level[i][k] > new_level[j][k]:
                                new_level[j][k] = level[i][k]
                    new_level[j][j] = 1 + min([level[j][t] for t in range(number_of_processes) if t != j])
            if round_count[i] == r:
                if has_key[i] and level[i][i] > key and (not 0 in val[i]):
                    decision[i] = 1
                else:
                    decision[i] = 0
        has_key = new_key  # to feel like a synchronous system
        val = new_val
        level = new_level
    return not (0 in decision)

def run_simulation(number_of_processes, max_r, iterations):
    """Runs the consensus simulation for a range of 'r' values.

    Args:
        number_of_processes (int): The number of processes for each simulation.
        max_r (int): The maximum value of 'r' (rounds) to test.
        iterations (int): The number of times to run the simulation for each 'r'.

    Returns:
        list: A list containing the number of successful agreements for each 'r'.
    """
    agreement = []
    for r_val in range(2, max_r + 1):
        count = [0, 0]
        for _ in range(iterations):
            count[random_attack(number_of_processes, r_val)] += 1
        agreement.append(count[1])
    return agreement

def plot_results(agreement, max_r, iterations):
    """Plots the simulation results.

    Args:
        agreement (list): A list of agreement counts from the simulation.
        max_r (int): The maximum value of 'r' used in the simulation.
        iterations (int): The number of iterations used in the simulation.
    """
    r_values = list(range(2, max_r + 1))
    one_per_r = [(1 - 1 / x) * iterations for x in r_values]

    plt.plot(r_values, agreement, c='green', label='Simulation Results')
    plt.plot(r_values, one_per_r, c='blue', label='Theoretical (1 - 1/r)')
    plt.xlabel("r (Number of Rounds)")
    plt.ylabel(f"Number of Agreements (out of {iterations})")
    plt.title("Consensus Agreement vs. Number of Rounds")
    plt.legend()
    plt.grid(True)
    plt.show()

if __name__ == "__main__":
    # Simulation parameters
    NUM_PROCESSES = 10
    MAX_ROUNDS = 20
    ITERATIONS = 1000

    # Run the simulation
    agreement_results = run_simulation(NUM_PROCESSES, MAX_ROUNDS, ITERATIONS)

    # Plot the results
    plot_results(agreement_results, MAX_ROUNDS, ITERATIONS)