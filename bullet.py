import pygame
import math
from pygame.sprite import Sprite
from settings import Settings
from paths import BASE_DIR

class Bullet(Sprite):
    """子弹"""
    def __init__(self):
        """初始化子弹"""
        super().__init__()
        self.settings = Settings()
        self.bullet_image = pygame.image.load(BASE_DIR / 'images' / 'bullet.png')
        self.original_image = self.bullet_image
        self.bullet_image_2d = self.bullet_image
        self.bullet_rect = self.bullet_image.get_rect()
        self.bullet_rect.center = (0, 0)
        self.bullet_x = 0.0
        self.bullet_y = 0.0
        self.angle = 0
        self.active = False
        self.image, self.rect = self.bullet_image, self.bullet_rect
    
    def face_player(self, angle, x=None, y=None):
        """设置子弹朝向，并可将子弹放到指定位置"""
        self.angle = angle
        if x is not None and y is not None:
            self.bullet_x = float(x)
            self.bullet_y = float(y)
        self.bullet_image_2d = pygame.transform.rotate(self.original_image, angle - 90)
        self.bullet_rect = self.bullet_image_2d.get_rect(center=(self.bullet_x, self.bullet_y))
        self.image = self.bullet_image_2d
        self.rect = self.bullet_rect
        self.active = True
    
    def move_bullet(self):
        """子弹飞行"""
        if self.active:
            rad = math.radians(self.angle)
            speed = self.settings.bullet_speed
            self.bullet_x += speed * math.cos(rad)
            self.bullet_y -= speed * math.sin(rad)
            self.bullet_rect.center = (round(self.bullet_x), round(self.bullet_y))
            self.rect = self.bullet_rect
            if (self.bullet_x < -10 or self.bullet_x > self.settings.screen_size[0] + 10 or
                self.bullet_y < -10 or self.bullet_y > self.settings.screen_size[1] + 10):
                self.active = False
                self.kill()