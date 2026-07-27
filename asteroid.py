import pygame
from circleshape import CircleShape
from constants import LINE_WIDTH


class Asteroid(CircleShape):
    def __init__(self, x, y, radius) -> None:
        super().__init__(x, y, radius)

    # overriding draw() method to draw the asteroid using pygame.draw.circle function
    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)


    # overriding the update() method so that it moves in a straight line at const. speed
    def update(self, dt):
        self.position += self.velocity * dt
