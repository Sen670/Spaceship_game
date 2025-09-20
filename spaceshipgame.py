import pygame
import math 
import random
import time
pygame.init()
pygame.mixer.init()

WIDTH = 800
HEIGHT = 800 

screen = pygame.display.set_mode((WIDTH,HEIGHT))
clock = pygame.time.Clock()
bullets = [] 


bg = pygame.image.load("images/starbg.png")
asteroid50 = pygame.image.load("images/asteroid50.png")
asteroid100 = pygame.image.load("images/asteroid100.png")
asteroid150 = pygame.image.load("images/asteroid150.png")
#star = pygame.image.load("images/star.png")
alienShip = pygame.image.load("images/alienShip.png")
#spaceRocket = pygame.image.load("images/spaceRocket.png")
#bangLarge = pygame.mixer.sound("sound/bangLarge.wav")
#bangSmall = pygame.mixer.sound("sound/banfSmall.wav")
#shoot = pygame.mixer.sound("sound/shoot.wav")

#bangLarge.set_volume(0.5)
#bangSmall.set_volume(0.3)
#shoot.set_volume(0.25)


class Asteroid:

    def __init__ (self):
        self.x = random.randint(WIDTH - 50,HEIGHT)
        self.y = random.randint(WIDTH - 50,HEIGHT)
        self.size = random.choice([50,50,70])
        self.xv = random.choice([-2,-1,1,2])
        self.yv = random.choice([-2,-1,1,2])

    def move(self):
        self.x = (self.x+self.xv)%WIDTH
        self.y = (self.y+self.yv)%HEIGHT

    def draw(self):
        pygame.draw.circle(screen,(200,200,200),(int(self.x), int(self.y)),self.size//2)

class Bullet:
    def __init__(self,x,y,angle):
        self.x = x 
        self.y = y
        self.angle = angle
        self.speed = 10 

    def move(self):
        self.x += math.cos(math.radians(self.angle)) * self.speed
        self.y -= math.sin(math.radians(self.angle)) * self.speed   

    def draw(self):
        pygame.draw.circle(screen,(200,200,200),(int(self.x), int(self.y)),10)

class Player:
    def __init__(self):
        self.x = WIDTH//2
        self.y = HEIGHT//2
        self.angle = 0
        self.w = 50
        self.h = 50

    def move(self):
        self.x %= WIDTH
        self.y %= HEIGHT

    def draw():
        pygame.draw.circle(screen,(200,200,200),(int(self.x), int(self.y)),3)

player = Player()
#asteroids = [Asteroid() for_in range(5)]
temp = []

for i in range(5):
    temp.append(Asteroid())

asteroids = temp

while True:
    clock.tick(60)
    screen.blit(bg,(0,0))
    
    for i in pygame.event.get():
        if i.type == pygame.QUIT:
            run = False
        if i.type == pygame.KEYDOWN and i.key == pygame.K_SPACE :
            bullets.append(Bullet(player.x,player.y,player.angle))
            print("bullets fired")


    #player.draw()
    for i in bullets:
        i.draw()

    for i in asteroids:
        i.draw()
    pygame.display.update()

pygame.quit()



    
            
        

        