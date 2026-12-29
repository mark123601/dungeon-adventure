import pygame
from settings import (ENEMY_COLOR)


class Enemy():
    def __init__(self, x, y):
       self.x = x
       self.y = y
       
       self.speed = 4
       self.health = 100

       self.width = 24
       self.height = 24
    def draw(self, screen):
        pygame.draw.rect(screen, ENEMY_COLOR, (self.x, self.y, self.width, self.height))
    def collide_with_player(self, player):
        enemy_rect = pygame.Rect(self.x, self.y, self.width, self.height)
        player_rect = pygame.Rect(player.x, player.y, player.width, player.height)
        return enemy_rect.colliderect(player_rect)

