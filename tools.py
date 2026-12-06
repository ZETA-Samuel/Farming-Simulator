# if player presses a key - q
# then show an axe animation

import pygame
from support import *

class Tools:

    def __init__(self,player,camera):

        self.player = player
        self.camera = camera

        self.frame_index = 0
        self.frame_speed = 8
        self.frame_status = 'down'

        self.selected_tool = 'axe'
        self.frame_status = 'left'

        self.is_using = False
        self.facing_right = False

        self.animations = {
            'axe': {
                # 'up': [],
                # 'down': [],
                'left': [],
                # 'right': [],
            },
            'hoe': {
            #     'up': [],
            #     'down': [],
                'left': [],
            #     'right': []
            }
        }

        self.import_assets()

        self.image = self.animations['axe']['left'][0]
        self.rect = self.image.get_rect()

        self.direction = pygame.math.Vector2() # later import from player

    def import_assets(self):

        for tool in self.animations:
            for direction in self.animations[tool]:
                full_path = f"animation/tools/{tool}/{direction}"

                frames = import_folder(full_path)

                if not frames:
                    raise ValueError(f'no animation frames found in {full_path}')

                self.animations[tool][direction] = frames

    def use_tool(self):

        if not self.is_using:
            if self.player.status == 'right':
                self.facing_right = True
            elif self.player.status == 'left':
                self.facing_right = False
            # rn up/down have the last horizontal side

            self.is_using = True
            self.frame_index = 0
            self.image = self.animations[self.selected_tool][self.frame_status][0]

    def animate(self,dt):


        if not self.is_using:
            return
        
        frames = self.animations[self.selected_tool][self.frame_status]

        self.frame_index += self.frame_speed * dt

        if self.frame_index >= len(frames):
            self.frame_index = 0
            self.is_using = False
            return

        self.image = frames[int(self.frame_index)]

    def update(self,dt):
        self.animate(dt)

    def draw(self,screen,offset):

        if not self.is_using or self.player.moving:
            return

        image = self.image
        if self.facing_right:
            image = pygame.transform.flip(image,True,False)

        rect = image.get_rect()
        if self.facing_right:
            rect.midleft = self.player.rect.midright
        else:
            rect.midright = self.player.rect.midleft
        # positioning axe relative to the player


        # camera offset
        zoom = self.camera.zoom
        offset = self.camera.offset 

        screen_x = (rect.centerx - offset.x) * zoom
        screen_y = (rect.centery - offset.y) * zoom

        scaled_image = pygame.transform.scale(image,(round(image.get_width() * zoom), round(image.get_height() * zoom)))

        scaled_rect = scaled_image.get_rect(center=(round(screen_x),round(screen_y)))

        screen.blit(scaled_image,scaled_rect)

        



