import pygame
class Player (pygame.sprite.Sprite) : 
    def __init__(self, SCREEN_WIDTH, SCREEN_HEIGHT) :
        super().__init__()
        self.image = pygame.image.load('player_ship.png')
        self.rect = self.image.get_rect()
        self.rect.centerx = SCREEN_WIDTH // 2
        self.rect.bottom = SCREEN_HEIGHT
        self.MoveAmount = 5
        self.lives = 5
        self.FireSound = pygame.mixer.Sound('player_fire.wav')
    def update(self, SCREEN_WIDTH) :
        key = pygame.key.get_pressed()
        if key[pygame.K_LEFT] and self.rect.left > 0 : 
            self.rect.x -= self.MoveAmount
        elif key[pygame.K_RIGHT] and self.rect.right < SCREEN_WIDTH : 
            self.rect.x += self.MoveAmount
    def reset(self, SCREEN_WIDTH, SCREEN_HEIGHT) : 
        self.rect.centerx = SCREEN_WIDTH // 2
        self.rect.bottom = SCREEN_HEIGHT