import math
import random

from settings import SHEEP_MOVE_DISTANCE, WOLF_MOVE_DISTANCE


class Sheep:
    def __init__(self, number, x, y):
        self.number = number
        self.x = x
        self.y = y
        self.is_alive = True

    def move(self):
        if not self.is_alive:
            return None  # rip :(

        direction = random.choice(["up", "down", "left", "right"])

        if direction == "up":
            self.y += SHEEP_MOVE_DISTANCE
        elif direction == "down":
            self.y -= SHEEP_MOVE_DISTANCE
        elif direction == "left":
            self.x -= SHEEP_MOVE_DISTANCE
        elif direction == "right":
            self.x += SHEEP_MOVE_DISTANCE

        return direction


class Wolf:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.move_distance = WOLF_MOVE_DISTANCE

    def distance_to(self, sheep):
        dx = sheep.x - self.x
        dy = sheep.y - self.y

        distance = math.sqrt(dx ** 2 + dy ** 2)

        return distance

    def chase(self, sheep):
        distance = self.distance_to(sheep)

        if distance <= self.move_distance:
            self.x = sheep.x
            self.y = sheep.y
            sheep.is_alive = False

            return "sheep eaten"

        else:
            dx = sheep.x - self.x
            dy = sheep.y - self.y

            self.x += (dx / distance) * self.move_distance
            self.y += (dy / distance) * self.move_distance

            return "sheep being chased"
























