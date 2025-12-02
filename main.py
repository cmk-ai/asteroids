import pygame
import sys
import constants
from logger import log_state, log_event
from player import Player
from asteroidfield import AsteroidField
from asteroids import Asteroids
from shot import Shot

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {constants.SCREEN_WIDTH}")
    print(f"Screen height: {constants.SCREEN_HEIGHT}")

    pygame.init()
    screen = pygame.display.set_mode((constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT))

    clock = pygame.time.Clock()
    dt = 0

    # Creating Group
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    # Player is the name of the class, not an instance of it
    # This must be done before any Player objects are created
    Player.containers = ( updatable, drawable)
    Asteroids.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    Shot.containers = (shots, updatable, drawable)

    player = Player( constants.SCREEN_WIDTH/2, constants.SCREEN_HEIGHT/2 )
    asteroid_field = AsteroidField()
    


    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        
        #print(f"dt = {dt}")
        
        #player = Player( constants.SCREEN_WIDTH/2, constants.SCREEN_HEIGHT/2 )
        # Using pygame Group 
        for draw_shape in drawable:
            draw_shape.draw(screen) 
        updatable.update(dt)
        #asteroids.update(dt)

        # Check for Collide (asteroid and player)
        for asteroid_one in asteroids:
            is_collides = asteroid_one.collides_with(player)
            if is_collides:
                log_event("player_hit")
                print("Game over!")
                sys.exit()
            # Check for Shoot (asteroid and shot)
            for shot in shots:
                if asteroid_one.collides_with(shot):
                    log_event("asteroid_shot")
                    shot.kill()
                    asteroid_one.split()
            
        
        pygame.display.flip()
        # limit the framerate to 60 FPS
        dt = clock.tick(60) / 1000
        


if __name__ == "__main__":
    main()
