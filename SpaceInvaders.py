import pygame
from random import randint
from time import sleep
from PlayerBullet import PlayerBullet
from Player import Player
from Alien import Alien
pygame.init()
SCREEN_WIDTH = 1200
SCREEN_HEIGHT = 800
DISPLAYSURF = pygame.display.set_mode((SCREEN_WIDTH,SCREEN_HEIGHT))
pygame.display.set_caption('Space Invaders')
FPS = 60
clock = pygame.time.Clock()
GameOver = False
class Game () : 
    def __init__(self,player,aliengroup,playerbulletgroup,alienbulletgroup) :
        self.player = player
        self.AlienGroup = aliengroup
        self.PlayerBulletGroup = playerbulletgroup
        self.AlienBulletGroup = alienbulletgroup
        self.AlienDirection = 'Right'
        self.AlienList = [[None] * 7 for _ in range(5)]
        self.AlienMoveAmount = 2
        self.AlienShiftAmount = 8
        self.score = 0
        self.round = 0
        WHITE = (255,255,255)
        self.font = pygame.font.Font('Facon.ttf',30)
        self.HitMessage = self.font.render('You\'ve been Hit !',True,WHITE)
        self.HitRect = self.HitMessage.get_rect()
        self.HitRect.center = (SCREEN_WIDTH//2,SCREEN_HEIGHT//2)
        self.ContinueMessage = self.font.render('Press Any Key To Continue',True,WHITE)
        self.ContinueRect = self.ContinueMessage.get_rect()
        self.ContinueRect.center = (SCREEN_WIDTH//2,SCREEN_HEIGHT//2 + 50)
        self.NewRoundSound = pygame.mixer.Sound('new_round.wav')
        self.PlayerHitSound = pygame.mixer.Sound('player_hit.wav')
        self.AlienHitSound = pygame.mixer.Sound('alien_hit.wav')
        self.BreachSound = pygame.mixer.Sound('breach.wav')
    def CreateAliens (self) : 
        for i in range(5) : 
            for j in range(7) : 
                self.AlienList[i][j] = Alien(100*j,40 + 50*i)
                self.AlienGroup.add(self.AlienList[i][j])
    def update (self) : 
        global GameOver
        shooting = None
        self.checkcollisions()
        for event in pygame.event.get() : 
            if event.type == pygame.QUIT : 
                GameOver = True
            elif event.type == pygame.KEYDOWN : 
                if event.key == pygame.K_SPACE : 
                    shooting = True
        if shooting : 
            self.PlayerBulletGroup.add(PlayerBullet(self.player))
            self.player.FireSound.play()
            shooting = False
        self.PlayerBulletGroup.update()
        self.MoveAliens()
        RandomNumber = randint(0,100)
        for i in range(5) : 
            for j in range(7) : 
                if i == RandomNumber and j == RandomNumber and self.AlienList[i][j]: 
                    self.AlienList[i][j].shoot(AlienBulletGroup)
                    break
        if not self.AlienGroup : 
            self.StartNewRound()
        if self.player.lives <= 0 or self.ReachedBottom(self.AlienGroup) : 
            self.EndGame()
    def checkcollisions(self) : 
        if pygame.sprite.spritecollide(self.player,self.AlienBulletGroup,False) : 
            self.PlayerHitSound.play() 
            self.player.lives -= 1
            self.AlienBulletGroup.empty()
            if self.player.lives > 0 : 
                self.PauseGame(self.HitMessage,self.HitRect,self.ContinueMessage,self.ContinueRect)
        for alien in self.AlienGroup : 
            if pygame.sprite.spritecollide(alien,self.PlayerBulletGroup,True) :
                for i in range(5) : 
                    for j in range(7) : 
                        if self.AlienList[i][j] == alien : 
                            self.AlienList[i][j] = None
                            break
                alien.kill()
                self.AlienHitSound.play()
                self.score += 100
    def StartNewRound (self) : 
        self.round += 1
        self.NewRoundSound.play()
        RoundMessage = self.font.render(f'ROUND {self.round}.  Get Ready !',True,(255,255,255))
        RoundRect = RoundMessage.get_rect()
        RoundRect.center = (SCREEN_WIDTH//2,SCREEN_HEIGHT//2)
        DISPLAYSURF.fill((0,0,255))
        DISPLAYSURF.blit(RoundMessage,RoundRect)
        pygame.display.update()
        sleep(3.5)
        self.PlayerBulletGroup.empty()
        self.AlienMoveAmount += 3
        self.AlienShiftAmount += 5
        self.CreateAliens()
        self.player.reset(SCREEN_WIDTH, SCREEN_HEIGHT)
    def PauseGame (self,text1,rect1,text2 = '',rect2 = (0,0,0,0)) : 
        global GameOver
        PAUSED = True
        while PAUSED : 
            DISPLAYSURF.fill((0,0,255))
            DISPLAYSURF.blit(text1,rect1)
            DISPLAYSURF.blit(text2,rect2)
            for event in pygame.event.get() : 
                if event.type == pygame.QUIT : 
                    PAUSED = False
                    GameOver = True
                if event.type == pygame.KEYDOWN :
                    PAUSED = False
            pygame.display.update()
    def MoveAliens(self) :
        def ChooseColumn (matrix,row,column,FROM) : 
            if row < 5 : 
                if matrix[row][column] : 
                    return matrix[row][column]
                else : 
                    return ChooseColumn(matrix,row+1,column,FROM)
            else : 
                if FROM == 'Right' : 
                    return ChooseColumn(matrix,row - 5,column-1,FROM)
                elif FROM == 'Left' : 
                    return ChooseColumn(matrix,row - 5,column+1,FROM)
        if self.AlienGroup : 
            LeftAlien = ChooseColumn(self.AlienList,0,0,'Left')
            RightAlien = ChooseColumn(self.AlienList,0,6,'Right')
        for alien in self.AlienGroup : 
            if self.AlienDirection == 'Right' : 
                alien.rect.x += self.AlienMoveAmount
            elif self.AlienDirection == 'Left' : 
                alien.rect.x -= self.AlienMoveAmount
            if RightAlien.rect.right >= SCREEN_WIDTH :
                self.AlienDirection = 'Left'
                alien.rect.y += self.AlienShiftAmount
            if LeftAlien.rect.left <= 0 : 
                self.AlienDirection = 'Right'
                alien.rect.y += self.AlienShiftAmount
    def draw (self) : 
        BLUE = (0,0,255)
        WHITE = (255,255,255)
        DISPLAYSURF.fill(BLUE)
        ScoreMessage = self.font.render(f'SCORE : {self.score}',True,WHITE)
        ScoreRect = ScoreMessage.get_rect()
        ScoreRect.centerx = SCREEN_WIDTH // 2
        ScoreRect.top = 5
        LivesMessage = self.font.render(f'LIVES : {self.player.lives}',True,WHITE)
        LivesRect = LivesMessage.get_rect()
        LivesRect.topright = (SCREEN_WIDTH - 5,5)
        RoundMessage = self.font.render(f'ROUND : {self.round}',True,WHITE)
        RoundRect = RoundMessage.get_rect()
        RoundRect.topleft = (5,5)
        DISPLAYSURF.blit(ScoreMessage,ScoreRect)
        DISPLAYSURF.blit(LivesMessage,LivesRect)
        DISPLAYSURF.blit(RoundMessage,RoundRect)
        pygame.draw.line(DISPLAYSURF,WHITE,(0,SCREEN_HEIGHT - 100),(SCREEN_WIDTH,SCREEN_HEIGHT - 100),3)
    def ReachedBottom (self,group) : 
        Reached = False
        for element in group : 
            if element.rect.bottom >= SCREEN_HEIGHT - 100 : 
                Reached = True
                break
        return Reached
    def EndGame (self) : 
        global GameOver
        PAUSED = True
        self.BreachSound.play()
        GameOverMessage = self.font.render(f'Game Over ! Final SCORE : {self.score}',True,(255,0,0))
        GameOverRect = GameOverMessage.get_rect()
        GameOverRect.center = (SCREEN_WIDTH//2,SCREEN_HEIGHT//2)
        PlayAgainMessage = self.font.render('Press Any Key To Play Again',True,(255,0,0))
        PlayAgainRect = PlayAgainMessage.get_rect()
        PlayAgainRect.center = (SCREEN_WIDTH//2,SCREEN_HEIGHT//2 + 50)
        while PAUSED : 
            DISPLAYSURF.fill((0,0,255))
            DISPLAYSURF.blit(GameOverMessage,GameOverRect)
            DISPLAYSURF.blit(PlayAgainMessage,PlayAgainRect)
            pygame.display.update()
            for event in pygame.event.get() : 
                if event.type == pygame.QUIT : 
                    PAUSED = False
                    GameOver = True
                elif event.type == pygame.KEYDOWN : 
                    PAUSED = False
                    self.player.lives = 5
                    self.score = 0
                    self.round = 0
                    self.AlienMoveAmount = 0
                    self.AlienShiftAmount = 0
                    self.AlienGroup.empty()
                    self.AlienBulletGroup.empty()
                    self.StartNewRound()

MainPlayer = Player(SCREEN_WIDTH, SCREEN_HEIGHT)
PlayerGroup = pygame.sprite.Group()
PlayerGroup.add(MainPlayer)
PlayerBulletGroup = pygame.sprite.Group()
AlienGroup = pygame.sprite.Group()
AlienBulletGroup = pygame.sprite.Group()
MainGame = Game(MainPlayer,AlienGroup,PlayerBulletGroup,AlienBulletGroup)
MainGame.StartNewRound()
while not GameOver : 
    MainGame.draw()
    MainGame.update()
    AlienGroup.draw(DISPLAYSURF)
    PlayerBulletGroup.draw(DISPLAYSURF)
    AlienBulletGroup.draw(DISPLAYSURF)
    AlienBulletGroup.update(SCREEN_HEIGHT)
    PlayerGroup.draw(DISPLAYSURF)
    PlayerGroup.update(SCREEN_WIDTH)
    pygame.display.update()
    clock.tick(FPS)
pygame.quit()