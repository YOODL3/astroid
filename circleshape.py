import pygame
from constants import LINE_WIDTH


# Base class for game objects
class CircleShape(pygame.sprite.Sprite):
    def __init__(self, x, y, radius, *groups):
        super().__init__(*groups)
        
        self.position = pygame.Vector2(x, y)
        self.velocity = pygame.Vector2(0, 0)
        self.radius = radius

    def draw(self, screen):
        pass

    def update(self, dt):
        # must override
        pass

    def collide_with(self, other):
        distance = self.position.distance_to(other.position)
        if distance < (self.radius + other.radius):
            return True
        return False