# ps3.py
# Solve a Travelling Salesman Problem using a genetic algorithm.
# Created for CSI 480 @ Champlain College
# Starter Code by David Kopec
# Completed by: Miles Smith
from __future__ import annotations
from genetic_algorithm import GeneticAlgorithm
from chromosome import Chromosome
from parse_tsp import parse_tsp
from random import shuffle, randint
import os


class TSPSolution(Chromosome):
    def __init__(self, path: list[int]):
        self.path = path

    @classmethod
    def setup_problem(cls, distances: list[list[float]]):
        cls.distances = distances
        cls.num_locations = len(distances)
    
    def fitness(self) -> float:
        total = 0.0
        for i in range(1, len(self.path)):
            total += self.distances[self.path[i - 1]][self.path[i]]
        total += self.distances[self.path[-1]][self.path[0]]  # return to start
        return 1.0 / total if total > 0 else float("inf")

    @classmethod
    def random_instance(cls) -> TSPSolution:
        path = list(range(cls.num_locations))
        shuffle(path)
        return cls(path)

    def crossover(self, other: TSPSolution) -> tuple[TSPSolution, TSPSolution]:
        n = len(self.path)
        if n < 3:
            return TSPSolution(self.path[:]), TSPSolution(other.path[:])
        start, end = sorted((randint(0, n - 1), randint(0, n - 1)))
        return (TSPSolution(self._ordered_child(self.path, other.path, start, end)),
                TSPSolution(self._ordered_child(other.path, self.path, start, end)))

    @staticmethod
    def _ordered_child(first: list[int], second: list[int], start: int, end: int) -> list[int]:
        child = [-1] * len(first)
        child[start:end + 1] = first[start:end + 1]
        taken = set(first[start:end + 1])
        fill = [city for city in second if city not in taken]
        j = 0
        for i in range(len(child)):
            if child[i] == -1:
                child[i] = fill[j]
                j += 1
        return child

    def mutate(self) -> None:
        n = len(self.path)
        if n < 2:
            return
        i, j = sorted((randint(0, n - 1), randint(0, n - 1)))
        self.path[i:j + 1] = reversed(self.path[i:j + 1])

    def __str__(self) -> str:
        return f"Path: {self.path}"


def path_cost(path: list[int], distances: list[list[float]]) -> float:
    """
    Calculate the total distance of a path.

    :param path: a list of location indices in the order they should be visited
    :param distances: a two-dimensional list of distances between each pair of locations
    """
    total_distance = 0.0
    for i in range(1, len(path)):
        total_distance += distances[path[i - 1]][path[i]]
    total_distance += distances[path[-1]][path[0]]
    return total_distance


def solution(locations: list[tuple[float, float]], distances: list[list[float]]) -> TSPSolution:
    """
    Use a genetic algorithm to find as short a path as possible
    visiting every city exactly once, returning to the start city.

    :param locations: a list of (x, y) coordinates for each city
    :param distances: a two-dimensional list of distances between each pair of cities

    Returns a list of city indices in the order they should be visited.
    """

    TSPSolution.setup_problem(distances)
    n = len(distances)

    population_size = 30 if n <= 10 else 60
    generations = 50 if n <= 10 else (300 if n <= 50 else 800)
    population = [TSPSolution.random_instance() for _ in range(population_size)]
    ga: GeneticAlgorithm[TSPSolution] = GeneticAlgorithm(
        population, threshold=float("inf"), max_generations=generations,
        mutation_chance=0.5, crossover_chance=0.9)
    return ga.run()


def plot_route(locations: list[tuple[float, float]], path: list[int]):
    """
    Plot a route on a scatter plot.

    :param locations: a list of (x, y) coordinates for each location
    :param path: a list of location indices in the order they should be visited
    """
    import matplotlib.pyplot as plt
    xs = [x for (x, y) in locations]
    ys = [y for (x, y) in locations]
    plt.scatter(xs, ys)
    for i in range(len(path)):
        plt.plot([xs[path[i]], xs[path[(i + 1) % len(path)]]], [ys[path[i]], ys[path[(i + 1) % len(path)]]], 'k-')
    plt.show()


if __name__ == "__main__":
    locations, distances = parse_tsp(os.path.dirname(os.path.realpath(__file__)) + "/data/dj38.tsp")
    sol = solution(locations, distances)
    print(sol)
    print(f"Cost: {path_cost(sol.path, distances)}")
   
