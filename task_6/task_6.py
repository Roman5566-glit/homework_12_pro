import threading
import time
import random
from typing import List


class Organism(threading.Thread):
    def __init__(self, name: str):
        super().__init__()
        self.name = name
        self.health = 100
        self.energy = random.randint(30, 70)
        self.is_alive = True
        self.daemon = True

    def run(self) -> None:
        """Life cycle of an organism"""
        print(f"{self.name} народився! (Енергія: {self.energy})")

        while self.is_alive and self.health > 0:
            time.sleep(1)

            self.energy -= random.randint(5, 15)

            if self.energy < 40:
                food_found = random.choice([True, False])
                if food_found:
                    self.energy += 30
                    print(f"{self.name} знайшов їжу! Енергія: {self.energy}")
                else:
                    self.health -= 20
                    print(f"{self.name} голодує! Здоров'я: {self.health}")

            if self.health <= 0 or self.energy <= 0:
                self.is_alive = False

        print(f"{self.name} загинув.")


if __name__ == "__main__":
    print("- СИМУЛЯЦІЯ ЕВОЛЮЦІЇ СТАРТУВАЛА -")

    population_names = ["Орг-A", "Орг-B", "Орг-C", "Орг-D", "Орг-E"]
    population: List[Organism] = [Organism(name) for name in population_names]

    for organism in population:
        organism.start()

    try:
        for _ in range(10):
            time.sleep(1)
            active_count = sum(1 for o in population if o.is_alive)
            print(f"Статус популяції: живих {active_count}/{len(population)}")
            if active_count == 0:
                break
    except KeyboardInterrupt:
        print("\nЗупинка симуляції...")

    print("-- СИМУЛЯЦІЯ ЗАВЕРШЕНА --")
