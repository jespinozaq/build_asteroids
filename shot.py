import pygame

from circleshape import CircleShape
from constants import SHOT_RADIUS, LINE_WIDTH

class Shot(CircleShape):
    def __init__(self, x, y) -> None:
        super().__init__(x,y, SHOT_RADIUS)

    # overriding draw() method
    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)


    # overriding the update() method
    def update(self, dt):
        self.position += self.velocity * dt

