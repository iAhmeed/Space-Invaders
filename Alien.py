import pygame
from AlienBullet import AlienBullet
class Alien (pygame.sprite.Sprite) : 
    def __init__(self,x,y) :
        super().__init__()
        self.image = pygame.image.load('alien.png')
        self.rect = self.image.get_rect()
        self.rect.topleft = (x,y)
        self.MoveAmount = 2
        self.ShiftAmount = 8
        self.FireSound = pygame.mixer.Sound('alien_fire.wav')
    def shoot (self, AlienBulletGroup) : 
        bullet = AlienBullet(self.rect.centerx,self.rect.bottom)
        bullet.add(AlienBulletGroup)
        self.FireSound.play()