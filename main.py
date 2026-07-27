import pygame
import sys

from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state, log_event
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    # creating two empty groups for game loop
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()

    # creating sprite group for asteroids and its container
    asteroids = pygame.sprite.Group()
    Asteroid.containers = (asteroids, updatable, drawable)

    # creating asteroidfield and setting its static containers field to only the updatable group (not drawable)
    asteroidfield = pygame.sprite.Group()
    AsteroidField.containers = (asteroidfield,updatable)

    # creating shots group (initializing)
    shots = pygame.sprite.Group()
    Shot.containers = (shots, drawable, updatable)

    # adding Player class to both groups 
    Player.containers = (updatable, drawable)


    # instantiating player object
    player = Player(x = SCREEN_WIDTH / 2, y = SCREEN_HEIGHT / 2)

    # instantiating AsteroidField object
    asteroid_field = AsteroidField()

    # creating a clock to use "delta time". Will be creating and keeping it as a float since dt is stored in .x sec
    clock = pygame.time.Clock()
    dt = 0.0

    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

	# using the screen's fill method to fill the screen with solid black. display.flip() refreshes screen.
        screen.fill("black")

        # drawing the player --> used to be player.draw(screen) changing this to be called with groups
        for dw in drawable:
            dw.draw(screen)
        

        dt = clock.tick(60)/1000
        updatable.update(dt)
        player.shot_cooldown -= dt

        for asteroid in asteroids:
            if asteroid.collides_with(player):
                log_event("player_hit")
                print("Game over!")
                sys.exit()

        for asteroid in asteroids:
            for shot in shots:
                if asteroid.collides_with(shot):
                    log_event("asteroid_shot")
                    asteroid.split()
                    shot.kill()

        pygame.display.flip()
        #dt = clock.tick(60)/1000
        


if __name__ == "__main__":
    main()
