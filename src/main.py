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
    EXIT_COLOR,
    VICTORY_FONT_SIZE,
    VICTORY_MESSAGE,
    VICTORY_TEXT_COLOR,
    RESTART_MESSAGE,
    RESTART_MESSAGE_COLOR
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

    font = pygame.font.Font(None, VICTORY_FONT_SIZE)

    victory_text = font.render(VICTORY_MESSAGE, True, VICTORY_TEXT_COLOR)
    restart_text = font.render(RESTART_MESSAGE, True, RESTART_MESSAGE_COLOR)

    text_width = victory_text.get_width()
    text_height = victory_text.get_height()

    text_x = (SCREEN_WIDTH // 2 ) - (text_width // 2)
    text_y = (SCREEN_HEIGHT // 2 ) - (text_height // 2)

    restart_x = (SCREEN_WIDTH // 2) - (restart_text.get_width() // 2 )
    restart_y = text_y + text_height + 12
 
    
    screen = pygame.display.set_mode(
        (SCREEN_WIDTH, SCREEN_HEIGHT)
    )

    pygame.display.set_caption(WINDOW_TITLE)
    clock = pygame.time.Clock()
    running = True
    game_won = False
    
    player = Player(TILE_SIZE, TILE_SIZE)
    
    
     #loop, mis uuendab ekraani ja kontollib keybordi keyid nagu ESC paneb mängu kinni
    
    while running:
        
        for event in pygame.event.get():
            
            if event.type == pygame.QUIT:
                running = False

            elif event.type == pygame.KEYDOWN:
                
                if event.key == pygame.K_ESCAPE:
                    running = False

                elif event.key == pygame.K_r:
                    
                    if game_won:
                        player.reset()
                        game_won = False
        
        
        if player.reached_exit():
            game_won = True
        if not player.reached_exit():
            player.movement()
        screen.fill(BACKGROUND_COLOR)
        draw_map(screen)
        player.draw(screen)
        if game_won == True:
            screen.blit(victory_text,(text_x, text_y))
            screen.blit(restart_text,(restart_x, restart_y))
        pygame.display.flip()
        clock.tick(FPS)
    pygame.quit()

if __name__ == "__main__":
    main()