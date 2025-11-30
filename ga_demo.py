"""
Genetic Algorithm Demo
Author: Nguyen Tai Duc
Student ID: XXXXXXXX
Course: Artificial Intelligence / Algorithm

This program demonstrates the Genetic Algorithm (GA)
for maximizing the function:
f(x) = x * sin(10*pi*x) + 1,  where x ∈ [0, 1]

Reference:
Ahmed F. Gad, GeneticAlgorithmPython (GitHub)
"""

import random
import math

POPULATION_SIZE = 20
GENERATIONS = 50
MUTATION_RATE = 0.1

def fitness(x):
    return x * math.sin(10 * math.pi * x) + 1

def create_individual():
    return random.uniform(0, 1)

def create_population():
    return [create_individual() for _ in range(POPULATION_SIZE)]

def selection(population):
    return max(population, key=fitness)

def crossover(parent1, parent2):
    alpha = random.random()
    return alpha * parent1 + (1 - alpha) * parent2

def mutation(individual):
    if random.random() < MUTATION_RATE:
        individual += random.uniform(-0.1, 0.1)
    return min(max(individual, 0), 1)

def genetic_algorithm():
    population = create_population()

    for generation in range(GENERATIONS):
        new_population = []

        for _ in range(POPULATION_SIZE):
            parent1 = selection(population)
            parent2 = selection(population)
            child = crossover(parent1, parent2)
            child = mutation(child)
            new_population.append(child)

        population = new_population
        best = selection(population)
        print(f"Generation {generation+1}: Best x = {best:.4f}, Fitness = {fitness(best):.4f}")

    return selection(population)

if __name__ == "__main__":
    best_solution = genetic_algorithm()
    print("\nBest solution found:")
    print("x =", best_solution)
    print("f(x) =", fitness(best_solution))
