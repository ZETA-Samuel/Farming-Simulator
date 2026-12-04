# if player presses a key - q
# then show an axe animation

import pygame
from support import *

class Tools:

    def __init__(self):
        self.frame_index = 0
        self.frame_status = 'down'

        self.selected_tool = 'axe'
        self.is_using = False

        self.animations = {
            'axe': {
                # 'up': [],
                # 'down': [],
                'left': [],
                # 'right': [],
            },
            # 'hoe': {
            #     'up': [],
            #     'down': [],
            #     'left': [],
            #     'right': []
            # }
        }

        self.import_assets()

        self.image = self.animations['axe']['left'][0]

        self.direction = pygame.math.Vector2() # later import from player

    def import_assets(self):
        for tool in self.animations:
            for direction in self.animations[tool]:
                full_path = f"animation/tools/{tool}/{direction}"

                frames = import_folder(full_path)

                if not frames:
                    raise ValueError(f'no animation frames found in {full_path}')

                self.animations[tool][direction] = frames


    def animate(self,dt):

        if self.is_using:
            # frames = self.animations[self.selected_tool][self.frame_status]

            keys = pygame.key.get_pressed()

            if keys[pygame.K_UP]:
                self.frame_status = 'up'

            elif keys[pygame.K_DOWN]:
                self.frame_status = 'down'

            if keys[pygame.K_LEFT]:
                self.frame_status = 'left'

            elif keys[pygame.K_RIGHT]:
                self.frame_status = 'right'

            if keys[pygame.K_q]:
                animation = self.frame_status
                self.frame_index += 3 * dt

                if self.frame_index > len(self.animations[self.frame_status]):
                    self.frame_index = 0

                self.image = self.animations[animation][int(self.frame_index)]

    def update(self,dt):
        self.animate(dt)


        



