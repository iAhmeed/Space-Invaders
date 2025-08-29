import pygame
class PlayerBullet (pygame.sprite.Sprite) : 
    def __init__(self,player) :
        super().__init__()
        self.image = pygame.image.load('green_laser.png')
        self.rect = self.image.get_rect()
        self.player = player
        self.rect.centerx = self.player.rect.centerx
        self.rect.bottom = self.player.rect.top
        self.speed = 5
    def update(self) :
        self.rect.y -= self.speed
        if self.rect.y <= 0 : 
            self.kill()