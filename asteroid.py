import pygame
import random

from circleshape import *
from constants import *
from logger import *

class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(
            screen,
            "white",
            self.position,
            self.radius,
            LINE_WIDTH,
        )

    def split(self):
        self.kill()

        if self.radius <= ASTEROID_MIN_RADIUS:
            return ASTEROID_SMALL_SCORE

        log_event("asteroid_split")

        angle = random.uniform(20, 50)

        new_velocity_1 = self.velocity.rotate(angle)
        new_velocity_2 = self.velocity.rotate(-angle)

        new_radius = self.radius - ASTEROID_MIN_RADIUS

        asteroid1 = Asteroid(self.position.x, self.position.y, new_radius)
        asteroid2 = Asteroid(self.position.x, self.position.y, new_radius)

        asteroid1.velocity = new_velocity_1 * 1.2
        asteroid2.velocity = new_velocity_2 * 1.2

        if self.radius > ASTEROID_MIN_RADIUS * 2:
            return ASTEROID_LARGE_SCORE

        return ASTEROID_MEDIUM_SCORE

    def update(self, dt: float) -> None:
        self.position += self.velocity * dt
        self.warp_position()


    