import pygame
import random

from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_event

class Asteroid(CircleShape):
    def __init__(self, x, y, radius) -> None:
        super().__init__(x, y, radius)

    # overriding draw() method to draw the asteroid using pygame.draw.circle function
    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)


    # overriding the update() method so that it moves in a straight line at const. speed
    def update(self, dt):
        self.position += self.velocity * dt


    # will kill asteroid if it is the smallest. Otherwise asteroids will split upon being shot
    def split(self):
        # killing initial asteroid shot
        self.kill()

        # handling smallest asteroid
        if self.radius <= ASTEROID_MIN_RADIUS:
            return

        # logging event
        log_event("asteroid_split")

        # calling random.uniform to generate a random angle between 20 and 50 degrees
        rand_ang = random.uniform(20, 50)
        first_asteroid_mvmt = pygame.math.Vector2(self.velocity).rotate(rand_ang)
        second_asteroid_mvmt = pygame.math.Vector2(self.velocity).rotate(-rand_ang)
        self.radius -=  ASTEROID_MIN_RADIUS

        # creating two new asteroid objects at current position with new radius
        first_asteroid = Asteroid(self.position[0], self.position[1], self.radius)
        second_asteroid = Asteroid(self.position[0],self.position[1], self.radius)

        # setting the  velocities for both asteroids accordingly
        first_asteroid.velocity = first_asteroid_mvmt * 1.2
        second_asteroid.velocity = second_asteroid_mvmt * 1.2
