import pygame
from constants import *

def main():
    pygame.init()    
    screen = pygame.display.set_mode((SCREEN_HEIGHT,SCREEN_WIDTH))
    clock = pygame.time.Clock()
    dt = 0

    #starting game loop 
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        clock.tick(60)
        dt = clock.get_time()/1000
        print(dt)
        pygame.Surface.fill(screen,(0,0,0))  
        pygame.display.flip()






if __name__ == "__main__":
    
    main()
    