import pygame
from settings import PLAYER_COLOR, TILE_SIZE
from level import DUNGEON_MAP

class Player:
    def __init__(self, x, y):
        self.start_x = x
        self.start_y = y
        
        self.x = x
        self.y = y
        
        self.speed = 4
        self.health = 100

        self.width = 24
        self.height = 24
    def draw(self, screen):
            pygame.draw.rect(screen, PLAYER_COLOR, (self.x, self.y, self.width, self.height))
    def get_tile_at(self, pixel_x, pixel_y):
            column = pixel_x // TILE_SIZE
            row = pixel_y // TILE_SIZE
            
            if row < 0 or row >= len(DUNGEON_MAP) or column < 0 or column >= len(DUNGEON_MAP[0]):
                return 1
            
            return DUNGEON_MAP[row][column]

        
    def movement(self):
            keys = pygame.key.get_pressed()

            if keys[pygame.K_w]:
                new_y = self.y - self.speed
                
                if not self.is_blocked(self.x, new_y):
                    self.y = new_y
            
            if keys[pygame.K_a]:
                new_x = self.x - self.speed
                
                if not self.is_blocked(new_x, self.y):
                    self.x = new_x
            
            if keys[pygame.K_d]:
                new_x = self.x + self.speed
                
                if not self.is_blocked(new_x, self.y):
                    self.x = new_x
            
            if keys[pygame.K_s]:
                new_y = self.y + self.speed
                
                if not self.is_blocked(self.x, new_y):
                    self.y = new_y  
    def is_blocked(self, x ,y):
            left = x
            right = x + self.width - 1
            top = y
            bottom = y + self.height - 1
            if self.get_tile_at(left, top) == 1:
                return True
            if self.get_tile_at(right, top) == 1:
                return True
            if self.get_tile_at(left, bottom) == 1:
                return True
            if self.get_tile_at(right, bottom) == 1:
                return True

            return False 
    def reached_exit(self):
            center_x = self.x + self.width // 2
            center_y = self.y + self.height // 2

            return self.get_tile_at(center_x, center_y) == 2
    def reset(self):
            self.x = self.start_x
            self.y = self.start_y
            self.health = 100
