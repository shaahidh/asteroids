import pygame
from constants import *

def main():
    pygame.init()    
    screen = pygame.display.set_mode((SCREEN_HEIGHT,SCREEN_WIDTH))
    font = pygame.font.SysFont("Arial",18,bold=True)
    clock = pygame.time.Clock()
    dt = 0

    #starting game loop 
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        #clock.tick(60)
        dt = clock.tick(60)/1000
        pygame.Surface.fill(screen,(0,0,0))
        fps_counter(clock,font,screen)  
        pygame.display.flip()

#function to display the fps
def fps_counter(clock,font,screen):
        fps = str(int(clock.get_fps()))
        fps_t = font.render(fps , 1, pygame.Color("RED"))
        screen.blit(fps_t,(0,0))




if __name__ == "__main__":
    
    main()
    