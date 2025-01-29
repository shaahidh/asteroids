import pygame
from constants import *
from player import Player

def main():
    pygame.init()    
    screen = pygame.display.set_mode((SCREEN_WIDTH,SCREEN_HEIGHT))
    font = pygame.font.SysFont("Arial",18,bold=True)
    clock = pygame.time.Clock()
    player = Player(x=SCREEN_WIDTH/2,y=SCREEN_HEIGHT/2)
    dt = 0

    #starting game loop 
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        #clock.tick(60)
        dt = clock.tick(60)/1000
        pygame.Surface.fill(screen,(0,0,0))
        # fps_counter(clock,font,screen)  
        player.draw(screen)
        player.update(dt)
        #player.move(dt)
        pygame.display.flip()

#function to display the fps
# def fps_counter(clock,font,screen):
#         fps = str(int(clock.get_fps()))
#         fps_t = font.render(fps , 1, pygame.Color("RED"))
#         screen.blit(fps_t,(0,0))




if __name__ == "__main__":
    
    main()
    