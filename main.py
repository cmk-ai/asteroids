import pygame
import constants
from logger import log_state
from player import Player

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
    # Player is the name of the class, not an instance of it
    # This must be done before any Player objects are created
    Player.containers = (updatable, drawable)

    player = Player( constants.SCREEN_WIDTH/2, constants.SCREEN_HEIGHT/2 )

    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        
        #print(f"dt = {dt}")
        dt = clock.tick(60) / 1000
        #player = Player( constants.SCREEN_WIDTH/2, constants.SCREEN_HEIGHT/2 )
        # Using pygame Group 
        for draw_shape in drawable:
            draw_shape.draw(screen) 
        updatable.update(dt)
        
        pygame.display.flip()
        


if __name__ == "__main__":
    main()
