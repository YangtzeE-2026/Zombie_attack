import pygame
import math
import random
from pygame.sprite import Sprite
from settings import Settings
from paths import BASE_DIR

class Zombie(Sprite):
    """僵尸"""
    def __init__(self):
        """初始化僵尸"""
        super().__init__()
        self.settings = Settings()
        self.zombie_image = pygame.image.load(BASE_DIR / 'images' / 'zombie.png')
        self.original_image = self.zombie_image
        self.zombie_image_2d = self.zombie_image
        self.zombie_rect = self.zombie_image.get_rect()
        self.zombie_rect.center = (0, 0)
        self.zombie_x = 0.0
        self.zombie_y = 0.0
        self.angle = 0
        self.active = False
    
    def place_zombie(self):
        """将僵尸放到随机位置"""
        self.zombie_x = random.randint(1,1200)
        self.zombie_y = random.randint(1,600)
        self.zombie_rect = self.zombie_image_2d.get_rect(center=(self.zombie_x, self.zombie_y))
        self.image = self.zombie_image_2d
        self.rect = self.zombie_rect
        self.active = True
    
    def move_zombie(self,player_x,player_y):
        """僵尸移动"""
        if self.active:
            x, y = self.zombie_x, self.zombie_y
            distance = math.dist((x, y),(player_x, player_y))
            if distance:
                gamma = self.settings.zombie_speed / distance
                x = x + gamma * (player_x - x)
                y = y + gamma * (player_y - y)
                self.zombie_x, self.zombie_y = x ,y
                self.zombie_rect.center = (round(self.zombie_x), round(self.zombie_y))
                self.rect = self.zombie_rect
            if (self.zombie_x < -10 or self.zombie_x > self.settings.screen_size[0] + 10 or
                self.zombie_y < -10 or self.zombie_y > self.settings.screen_size[1] + 10):
                self.active = False
                self.kill()