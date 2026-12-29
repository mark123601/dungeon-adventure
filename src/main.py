import pygame
from player import (Player)
from settings import (
    SCREEN_WIDTH,
    SCREEN_HEIGHT,
    FPS,
    WINDOW_TITLE,
    BACKGROUND_COLOR,
    TILE_SIZE,
    WALL_COLOR,
    FLOOR_COLOR,
    EXIT_COLOR
)
from level import (DUNGEON_MAP)

def draw_map(screen):
    for row_index, row in enumerate(DUNGEON_MAP):
        for column_index, tile in enumerate(row):
        
            if tile == 1:
                tile_color = WALL_COLOR

            elif tile == 0:
                tile_color = FLOOR_COLOR

            elif tile == 2:
                tile_color = EXIT_COLOR

            x = column_index * TILE_SIZE
            y = row_index * TILE_SIZE

            pygame.draw.rect(screen, tile_color, (x, y, TILE_SIZE, TILE_SIZE))
#funtsioon on def main see vastueab prg meie ekraani ja klavia tuuri esc nuppi jälgib see on loopi all 
def main():
    pygame.init()

    screen = pygame.display.set_mode(
        (SCREEN_WIDTH, SCREEN_HEIGHT)
    )

    pygame.display.set_caption(WINDOW_TITLE)
    clock = pygame.time.Clock()
    running = True
    
    player = Player(TILE_SIZE, TILE_SIZE)
    
    
     #loop, mis uuendab ekraani ja kontollib keybordi keyid nagu ESC paneb mängu kinni
    
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
        player.movement()
        if player.reached_exit():
            print("Level Completed!")
            running = False
        
        screen.fill(BACKGROUND_COLOR)
        draw_map(screen)
        player.draw(screen)
        pygame.display.flip()
        clock.tick(FPS)
    pygame.quit()

if __name__ == "__main__":
    main()