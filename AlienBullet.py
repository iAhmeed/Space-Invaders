import pygame
class AlienBullet (pygame.sprite.Sprite) : 
    def __init__(self,x,y ) :
        super().__init__()
        self.image = pygame.image.load('red_laser.png')
        self.rect = self.image.get_rect()
        self.rect.top = y
        self.rect.centerx = x
        self.speed = 5
    def update(self, SCREEN_HEIGHT) :
        self.rect.y += self.speed
        if self.rect.y >= SCREEN_HEIGHT :
            self.kill()