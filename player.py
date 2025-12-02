import constants
from circleshape import CircleShape
import pygame
from shot import Shot
import pygame
from circleshape import CircleShape
from constants import (
    LINE_WIDTH,
    PLAYER_RADIUS,
    PLAYER_SHOOT_SPEED,
    PLAYER_SPEED,
    PLAYER_TURN_SPEED,
)
from shot import Shot
class Player(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, constants.PLAYER_RADIUS)
        self.rotation = 0
        self.shot_cooldown_timer = 1
    
    # in the Player class
    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]
    
    def draw(self, screen):
        # must override
        polygon = pygame.draw.polygon(screen, "white", self.triangle(), constants.LINE_WIDTH)


    def rotate(self, dt):
        # If you're using a non-QWERTY keyboard, 
        # you may want to change the keybindings 
        # in the code to something other than the W, A, S and D keys.
        self.rotation = self.rotation + (constants.PLAYER_TURN_SPEED * dt)
        #print(f"*** inside rotation {constants.PLAYER_TURN_SPEED * dt} === {self.rotation}")
    
    def update(self, dt):
        # must override
        keys = pygame.key.get_pressed()
        #print(f"***** inside Player update ***** {len(keys)}, {sum(keys)}")

        if keys[pygame.K_a]:
            # ? To go left instead of right when a is pressed, reverse dt
            #print(f"*****   inside K_a {keys[pygame.K_a]}")
            self.rotate(-dt)
        if keys[pygame.K_d]:
            # ?
            #print(f"*****   inside K_d {keys[pygame.K_d]}")
            self.rotate(dt)
        if keys[pygame.K_w]:
            # ?
            #print(f"*****   inside K_d {keys[pygame.K_d]}")
            self.move(+dt)
        if keys[pygame.K_s]:
            # ?
            #print(f"*****   inside K_d {keys[pygame.K_d]}")
            self.move(-dt)
        if keys[pygame.K_SPACE]:
            self.shot_cooldown_timer -= dt
            self.shoot()

    def move(self, dt):
        unit_vector = pygame.Vector2(0, 1)
        rotated_vector = unit_vector.rotate(self.rotation)
        rotated_with_speed_vector = rotated_vector * constants.PLAYER_SPEED * dt
        self.position += rotated_with_speed_vector

    def shoot(self):
        # Prevent Player from shooting, if current value of timer is greater than 0
        if self.shot_cooldown_timer > 0:
            return
        self.shot_cooldown_timer = constants.PLAYER_SHOOT_COOLDOWN_SECONDS
        shot = Shot(self.position.x, self.position.y)
        shot.velocity = pygame.Vector2(0, 1).rotate(self.rotation) * PLAYER_SHOOT_SPEED
        

