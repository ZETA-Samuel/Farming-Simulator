# /// script
# dependencies = [
#     "pytmx",
# ]
# ///

import asyncio
import pygame
from settings import *
from level import Level
from tools import Tools

class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        self.clock = pygame.time.Clock()
        self.level = Level()
        self.player = self.level.player

        self.camera = self.level.all_sprites

        self.tools = Tools(self.player,self.camera)
        pygame.display.set_caption("Farming Sim")

    async def run(self):
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return

                if event.type == pygame.KEYDOWN:

                    if event.key == pygame.K_q:
                        self.tools.use_tool()
                        self.selected_tool = 'axe'

                    if event.key == pygame.K_e:
                        self.tools.selected_tool = 'hoe'
                        self.tools.use_tool()
                            
                    if event.key == pygame.K_w:
                        self.tools.is_using = False

                self.level.input(event)

            dt = self.clock.tick(60) / 1000
            self.level.run(dt)
            self.tools.update(dt)
            self.tools.draw(self.screen,self.camera.offset)
            pygame.display.flip()
            await asyncio.sleep(0)


async def main():
    game = Game()
    await game.run()


if __name__ == '__main__':
    asyncio.run(main())
