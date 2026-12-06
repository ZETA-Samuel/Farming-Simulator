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
from info import Panel

class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        self.clock = pygame.time.Clock()
        self.level = Level()
        self.player = self.level.player
        self.inventory = self.level.inventory
        self.panel = Panel(self.screen,self.inventory)

        self.shop_active = False

        self.camera = self.level.all_sprites

        self.tools = Tools(self.player,self.camera)
        pygame.display.set_caption("Farming Sim")

    async def run(self):
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return

                self.panel.handle_event(event)
                if self.panel.help_open:
                    continue

                if event.type == pygame.KEYDOWN and not self.level.shop_open:

                    if event.key == pygame.K_q:
                        self.tools.selected_tool = 'axe'
                        self.tools.use_tool()

                    if event.key == pygame.K_e and not self.level.near_shop:
                        print("E pressed, near_shop:", self.level.near_shop)
                        self.tools.selected_tool = 'hoe'
                        self.tools.use_tool()
                        self.level.hoe()
                            
                    if event.key == pygame.K_w or event.key == pygame.K_a or event.key == pygame.K_s or event.key == pygame.K_d:
                        self.tools.is_using = False

                    if event.key == pygame.K_z:
                        self.panel.show()

                self.level.input(event)

            dt = self.clock.tick(60) / 1000
            if self.panel.help_open:
                dt = 0
            self.level.run(dt)
            self.tools.update(dt)
            self.tools.draw(self.screen,self.camera.offset)
            self.panel.draw(self.level.selected_seed)
            pygame.display.flip()
            await asyncio.sleep(0)


async def main():
    game = Game()
    await game.run()


if __name__ == '__main__':
    asyncio.run(main())
