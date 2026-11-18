import math
import pygame
import sys
from settings import Settings
from bullet import Bullet as bt

class EventsManager:
    """事件管理器"""
    def __init__(self,za_self):
        self.ext_param = za_self
        self.player_speed = Settings().player_speed
        self.bt = getattr(za_self, "bt", bt())
        self.tick = 0
        self.event_dictionary = {
        pygame.QUIT:self.quit_game,
        pygame.KEYDOWN:self.start_move,
        pygame.KEYUP:self.stop_move
        }
    
    def quit_game(self):
        pygame.quit()
        sys.exit()

    def start_move(self):
        self.ext_param.moving_active = True
        self.tick = 1
    
    def stop_move(self):
        self.ext_param.moving_active = False
    
    def move_forword(self,direction):
        if self.ext_param.moving_active:
            x, y = self.ext_param.player_x, self.ext_param.player_y
            distance = math.dist((x, y),(self.ext_param.mouse_x, self.ext_param.mouse_y))
            if distance:
                gamma = self.player_speed / distance
                x = x + direction * gamma * (self.ext_param.mouse_x - x)
                y = y + direction * gamma * (self.ext_param.mouse_y - y)
                self.ext_param.player_x, self.ext_param.player_y = x ,y
                self.update_origin(x,y)
    
    def move_horizontal(self,direction):
        if self.ext_param.moving_active:
            if self.tick:
                self.tick = 0
                self.ext_param.temp_mx, self.ext_param.temp_my = self.ext_param.mouse_x, self.ext_param.mouse_y
                self.ext_param.temp_px, self.ext_param.temp_py = self.ext_param.player_x, self.ext_param.player_y
                self.distance = self.player_speed
            else:
                mouse_x, mouse_y = self.ext_param.temp_mx, self.ext_param.temp_my
                x, y = self.ext_param.temp_px, self.ext_param.temp_py
                self.distance += self.player_speed
                try:
                    alpha = (x - mouse_x) / (y - mouse_y)
                    beta = alpha ** 2 + 1
                    _x = (beta * x + direction * (beta * self.distance ** 2) ** 0.5) / beta
                    _y = -alpha * _x + y+ alpha * x
                    self.update_origin(_x,_y)    
                except:
                    pass
    
    def shoot(self,angle):
        if not self.bt.active:
            spawn_x, spawn_y = self.ext_param.player_rect.center
            self.bt.face_player(angle, spawn_x, spawn_y)
            self.ext_param.bullets.add(self.bt)

    def update_origin(self,x,y):
        if 0 < x < 1200 and 0 < y < 800:
            self.ext_param.player_rect.center = (round(x), round(y))