import pygame

class Animal:
    def __init__(self,x,y):
        self.width = 40
        self.height = 15

        self.pos = pygame.Vector2(x,y)

        self.animal = pygame.Rect(self.width,self.height,(self.pos))

        def draw(self,surface):
            pygame.draw.rect(surface,'red',self.animal)