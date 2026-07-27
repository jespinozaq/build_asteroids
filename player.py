import pygame
from constants import PLAYER_RADIUS, LINE_WIDTH, PLAYER_TURN_SPEED, PLAYER_SPEED, PLAYER_SHOOT_SPEED, SHOT_RADIUS, PLAYER_SHOOT_COOLDOWN_SECONDS
from circleshape import CircleShape
from shot import Shot

class Player(CircleShape):
    def __init__(self, x, y) -> None:
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation = 0
        self.shot_cooldown = 0

    # in the Player class
    def triangle(self) -> list[pygame.Vector2]:
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        
        return [a, b, c]


    def draw(self, screen: pygame.Surface) -> None:
         pygame.draw.polygon(screen, "white", self.triangle(), LINE_WIDTH)


    def rotate(self, dt) -> float:
        return self.rotation + PLAYER_TURN_SPEED * dt


    def update(self, dt) -> None:
        keys = pygame.key.get_pressed()
        
        if keys[pygame.K_a]:
            self.rotation = self.rotate(-dt)

        if keys[pygame.K_d]:
            self.rotation = self.rotate(dt)

        if keys[pygame.K_w]:
            self.move(dt)

        if keys[pygame.K_s]:
            self.move(-dt) 

        if keys[pygame.K_SPACE]:
            self.shoot()


    # returns vector dunno how to show that with -> atm
    def move(self, dt):
        unit_vector = pygame.Vector2(0, 1)
        rotated_vector = unit_vector.rotate(self.rotation)
        rotated_with_speed_vector = rotated_vector * PLAYER_SPEED * dt
        self.position += rotated_with_speed_vector

    
    # shoot method that creates new shot, sets it's velocity, rotates the vector to the direction player is facing
    # and scales it up (multiplies by PLAYER_SHOOT_SPEED)
    def shoot(self):
        if self.shot_cooldown <= 0:
            self.shot_cooldown = PLAYER_SHOOT_COOLDOWN_SECONDS

            shot = Shot(self.position, SHOT_RADIUS)
            shot.velocity = pygame.Vector2(0,1)
            shot.velocity = pygame.math.Vector2.rotate(shot.velocity, self.rotation)
            shot.velocity *= PLAYER_SHOOT_SPEED

