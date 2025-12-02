import pygame
from circleshape import CircleShape
import constants

import random
from constants import ASTEROID_MIN_RADIUS, LINE_WIDTH
from logger import log_event

class Asteroids(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x,y,radius)
    
    

    def draw(self, screen):
        # must override
        circle = pygame.draw.circle(screen, "white", self.position, self.radius ,constants.LINE_WIDTH)
    
    def update(self, dt):
        # must override
        self.position += self.velocity * dt
    
    def split(self):
        self.kill()

        if self.radius <= ASTEROID_MIN_RADIUS:
            return

        log_event("asteroid_split")

        random_angle = random.uniform(20, 50)

        a = self.velocity.rotate(random_angle)
        b = self.velocity.rotate(-random_angle)

        new_radius = self.radius - ASTEROID_MIN_RADIUS
        asteroid = Asteroids(self.position.x, self.position.y, new_radius)
        asteroid.velocity = a * 1.2
        asteroid = Asteroids(self.position.x, self.position.y, new_radius)
        asteroid.velocity = b * 1.2