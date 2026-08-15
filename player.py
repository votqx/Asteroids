import pygame

from shot import *
from constants import *
from circleshape import *

class Player(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation = 0
        self.shoot_cooldown = 0

    def triangle(self) -> list[pygame.Vector2]:
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]

    def draw(self, screen):
        pygame.draw.polygon(
            screen,
            "white",
            self.triangle(),
            LINE_WIDTH,
        )

    def shoot(self):

        if self.shoot_cooldown > 0:
            return

        shot = Shot(self.position.x, self.position.y)

        shot.velocity = pygame.Vector2(0,1).rotate(self.rotation)
        shot.velocity *= PLAYER_SHOOT_SPEED

        self.shoot_cooldown = PLAYER_SHOOT_COOLDOWN_SECONDS
    
    def rotate(self, dt: float) -> None:
        self.rotation += PLAYER_TURN_SPEED * dt

    def move(self, dt: float) -> None:
        forward = pygame.Vector2(0,1).rotate(self.rotation)

        if pygame.key.get_pressed()[pygame.K_w]:
            self.position += forward * PLAYER_SPEED *dt

        if pygame.key.get_pressed()[pygame.K_s]:
            self.position -= forward * PLAYER_SPEED * dt
        

    def update(self, dt: float) -> None:
        self.shoot_cooldown -= dt

        keys = pygame.key.get_pressed()

        if keys[pygame.K_a]:
            self.rotate(-dt)

        if keys[pygame.K_d]:
            self.rotate(dt)

        self.move(dt)

        if keys[pygame.K_SPACE]:
            self.shoot()

        # Put player in the boundary

        self.position += self.velocity * dt

        if self.position.x - self.radius < 0:
            self.position.x = self.radius

        if self.position.x + self.radius > SCREEN_WIDTH:
            self.position.x = SCREEN_WIDTH - self.radius

        if self.position.y - self.radius < 0:
            self.position.y = self.radius

        if self.position.y + self.radius > SCREEN_HEIGHT:
            self.position.y = SCREEN_HEIGHT - self.radius