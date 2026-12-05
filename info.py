import pygame

from pathlib import Path

class Panel:

    def __init__(self,screen):

        self.active = 1
        self.screen = screen

        panel_dir = Path(__file__).resolve().parent / "animation" / "panel"
        self.panel = {
            'character': pygame.image.load(str(panel_dir / "character.png")).convert_alpha(),
        }

        for name in self.panel:
            self.panel[name] = pygame.transform.scale(self.panel[name],(100,85))

    def show(self):
        self.active *= -1

    def update(self):

        pass

    def close(self):

        self.active = -1

    def draw(self):

        if self.active == -1:
            return

        for name in self.panel:
            # print(name)
            self.screen.blit(self.panel[name],(20,20))