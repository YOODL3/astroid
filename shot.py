import pygame
from circleshape import CircleShape

class Shot(CircleShape):
    containers = None  # to be set by main.py

    def __init__(self, x, y, radius, *groups):
        super().__init__(x, y, radius, *groups)

    def draw(self, screen):
        pygame.draw.circle(screen, "red", self.position, self.radius)

    def update(self, dt):
        displacement = self.velocity * (dt / 1000)
        self.position += displacement