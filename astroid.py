import pygame
from circleshape import CircleShape
from constants import LINE_WIDTH

class Astroid(CircleShape):
    containers = None  # to be set by main.py

    def __init__(self, x, y, radius, *groups):
        super().__init__(x, y, radius, *groups)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        displacement = self.velocity * (dt / 1000)
        self.position += displacement