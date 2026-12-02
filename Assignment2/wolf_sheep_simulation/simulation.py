import random

from animals import Sheep, Wolf

from settings import (
    MAX_ROUNDS,
    SHEEP_COUNT,
    INITIAL_POSITION_LIMIT,
    WOLF_START_POSITION
)

from json_handler import save_json
from csv_handler import save_csv

class Simulation:
    def __init__(self):
        self.wolf = Wolf(
            WOLF_START_POSITION[0],
            WOLF_START_POSITION[1]
        )

        self.sheep_list = []

        for number in range(1, SHEEP_COUNT + 1):
            x = random.uniform(
                -INITIAL_POSITION_LIMIT,
                 INITIAL_POSITION_LIMIT
            )

            y = random.uniform(
                -INITIAL_POSITION_LIMIT,
                 INITIAL_POSITION_LIMIT
            )

            sheep = Sheep(number, x, y)

            self.sheep_list.append(sheep)

        self.round_no = 0
        self.max_rounds = MAX_ROUNDS

        self.history = []


    def count_alive_sheep(self):
        alive_sheep_count = 0

        for sheep in self.sheep_list:
            if sheep.is_alive:
                alive_sheep_count += 1

        return alive_sheep_count


    def find_closest_sheep(self):
        closest_sheep = None
        shortest_distance = float("inf")

        for sheep in self.sheep_list:
            if sheep.is_alive:
                wolf_distance = self.wolf.distance_to(sheep)

                if wolf_distance < shortest_distance:
                    shortest_distance = wolf_distance
                    closest_sheep = sheep

        return closest_sheep

    def create_snapshot(self):
        sheep_positions = []

        for sheep in self.sheep_list:
            if sheep.is_alive:
                sheep_positions.append([sheep.x, sheep.y])
            else:
                sheep_positions.append(None)

        snapshot = {
            "round_no": self.round_no,
            "wolf_position": [self.wolf.x, self.wolf.y],
            "sheep_position": sheep_positions
        }

        return snapshot


    def run_round(self):
        self.round_no += 1

        for sheep in self.sheep_list:
            if sheep.is_alive:
                sheep.move()

        closest_sheep = self.find_closest_sheep()

        action = "none"
        target_number = None

        if closest_sheep is not None:
            target_number = closest_sheep.number

            action = self.wolf.chase(closest_sheep)

        snapshot = self.create_snapshot()
        self.history.append(snapshot)

        return {
            "round_number": self.round_no,
            "action": action,
            "target_number": target_number,
            "alive_sheep": self.count_alive_sheep()
        }


    def run(self):
        print("-----simulation start-----")

        while (
            self.round_no < self.max_rounds
            and self.count_alive_sheep() > 0
        ):
            result = self.run_round()

            self.display_round_status(result)

        print("\n-----simulation end-----")
        print(f"Number of rounds: {self.round_no}")

        alive = self.count_alive_sheep()
        eaten = SHEEP_COUNT - alive

        print(f"Sheep survived: {alive}")
        print(f"Sheep eaten: {eaten}")

        if alive == 0:
            print("Simulation ended: the wolf has eaten all the sheep.")
        elif self.round_no >= self.max_rounds:
            print("Simulation ended: the sheep survived the round limit.")

        save_json(self.history, "pos.json")
        print("json file saved")

        save_csv(self.history, "alive.csv")
        print("csv file saved")





    def display_round_status(self, result):
        print(f"\nRound: {result['round_number']}")

        print(
            f"Wolf position: "
            f"({self.wolf.x:.3f}, {self.wolf.y:.3f})"
        )

        print(f"Alive sheep: {result['alive_sheep']}")

        if result["action"] == "sheep being chased":
            print(
                f"The wolf is chasing sheep number {result['target_number']}."
            )

        elif result["action"] == "sheep eaten":
            print(
                f"The wolf has eaten sheep number {result['target_number']}."
            )

        else:
            print("Wolf is idle.")