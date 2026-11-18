import pygame
import math
import time
from settings import Settings
from bullet import Bullet as bt
from zombie import Zombie as zb
from player import EventsManager
from paths import BASE_DIR

class ZombieAttack:
    """游戏"""
    def __init__(self):
        """初始化游戏，并创建游戏资源"""
        pygame.init()
        self.temp_x, self.temp_y = None, None
        self.clock = pygame.time.Clock()
        self.settings = Settings()
        self.bt = bt()
        self.zb = zb()
        self.zombie_spawn_timer = 30
        self.bullets = pygame.sprite.Group()
        self.zombies = pygame.sprite.Group()
        self.eventsmanager = EventsManager(self)
        self.screen = pygame.display.set_mode(self.settings.screen_size)
        self.render_images()
        self.player_x, self.player_y = self.settings.player_origin
        self.moving_active = False
        pygame.display.set_caption("Zombie Attack")

    def run_game(self):
        """启动游戏"""
        while True:
            self.check_events()
            pygame.display.flip()
            self.clock.tick(60)
            self.face_mouse()
            self.move()
            self.bt.move_bullet()
            self.spawn_zombie()
            for zombie in self.zombies.sprites():
                zombie.move_zombie(self.player_x, self.player_y)
            self.screen.fill(self.settings.bg_colour)
            self.screen.blit(self.safe_zone_image,self.safe_zone_rect)
            self.screen.blit(self.player_image_2d,self.player_rect)
            self.bullets.draw(self.screen)
            self.zombies.draw(self.screen)
            
    def check_events(self):
        """检查事件"""
        for self.event in pygame.event.get():
            if self.event.type in self.eventsmanager.event_dictionary:
                self.eventsmanager.event_dictionary[self.event.type]()
        self.check_collision()
        self.check_victory()
    
    def face_mouse(self):
        """使玩家面向鼠标指针"""
        self.mouse_x, self.mouse_y = pygame.mouse.get_pos()
        self.player_x, self.player_y = self.player_rect.center
        self.delta_x = self.mouse_x - self.player_x
        self.delta_y = self.mouse_y - self.player_y
        rad = math.atan2(-self.delta_y, self.delta_x)
        self.angle = math.degrees(rad)
        self.player_image_2d = pygame.transform.rotate(self.player_image, self.angle - 90)
        self.player_rect = self.player_image_2d.get_rect(center=(self.player_x, self.player_y))
        
    def move(self):
        """响应按键"""
        if pygame.key.get_pressed()[pygame.K_w]:
            self.eventsmanager.move_forword(direction=1)
        if pygame.key.get_pressed()[pygame.K_s]:
            self.eventsmanager.move_forword(direction=-1)
        if pygame.key.get_pressed()[pygame.K_a]:
            self.eventsmanager.move_horizontal(direction=-1)
        if pygame.key.get_pressed()[pygame.K_d]:
            self.eventsmanager.move_horizontal(direction=1)
        if pygame.key.get_pressed()[pygame.K_SPACE]:
            self.eventsmanager.shoot(angle=self.angle)

    def render_images(self):
        self.player_image = pygame.image.load(BASE_DIR / 'images' / 'player.png')
        self.player_image_2d = self.player_image
        self.player_rect = self.player_image.get_rect()
        self.player_rect.center = self.settings.player_origin
        self.win_image = pygame.image.load(BASE_DIR / 'images' / 'win.png')
        self.win_rect = self.win_image.get_rect()
        self.win_rect.center = (600,400)
        self.die_image = pygame.image.load(BASE_DIR / 'images' / 'die.png')
        self.die_rect = self.die_image.get_rect()
        self.die_rect.center = (600,400)
        self.safe_zone_image = pygame.image.load(BASE_DIR / 'images' / 'safe_zone.png')
        self.safe_zone_rect = self.safe_zone_image.get_rect()
        self.safe_zone_rect.topleft = (0,0)


    def check_collision(self):
        """检查碰撞"""
        hits1 = pygame.sprite.groupcollide(self.bullets, self.zombies, True, True)
        if hits1:
            self.bt.active = False
        for zombie in self.zombies.sprites():
            if self.player_rect.colliderect(zombie.rect):
                zombie.kill()
                self.settings.hp -= 1

    def check_victory(self):
        """检查胜负情况"""
        if self.settings.hp <= 0:
            self.screen.blit(self.die_image,self.die_rect)
            pygame.display.flip()
            time.sleep(3)
            self.__init__()
        if self.player_x < 240 and self.player_y < 200:
            self.screen.blit(self.win_image,self.win_rect)
            pygame.display.flip()
            time.sleep(3)
            self.__init__()


    def spawn_zombie(self):
        """生成僵尸"""
        self.zombie_spawn_timer += 1
        if self.zombie_spawn_timer >= self.settings.spawn_time:
            new_zombie = zb()
            new_zombie.place_zombie()
            self.zombies.add(new_zombie)
            self.zombie_spawn_timer = 0

if __name__ == "__main__":    
    ai = ZombieAttack()
    ai.run_game()