import pygame
from enemy import (Enemy)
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
    RESTART_MESSAGE_COLOR,
    ENEMY_START_POSITION,
    HEALTH_COLOR,
    HEALTH_BAR_WIDTH,
    HEALTH_BAR_HEIGHT 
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
    health_font = pygame.font.Font(None, 28)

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
    player_hit = False

    enemy = Enemy(ENEMY_START_POSITION[0], ENEMY_START_POSITION[1])
    
    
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
                        player_hit = False
        
        
        if player.reached_exit():
            game_won = True
        if not game_won():
            player.movement()
        if enemy.collide_with_player(player):
            if not player_hit:
                player.health -= 10
                player_hit = True

        else:
            player_hit = False
        health_text1 = f"Health: {player.health}"
        health_text = health_font.render(health_text1, True, HEALTH_COLOR)
        screen.fill(BACKGROUND_COLOR)
        draw_map(screen)
        player.draw(screen)
        enemy.draw(screen)
        screen.blit(health_text, (20, 20))
       
        if game_won == True:
            screen.blit(victory_text,(text_x, text_y))
            screen.blit(restart_text,(restart_x, restart_y))
            
        pygame.display.flip()
        clock.tick(FPS)
    pygame.quit()

if __name__ == "__main__":
    main()