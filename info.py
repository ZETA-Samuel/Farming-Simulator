import pygame

from pathlib import Path

class Panel:

    def __init__(self,screen,inventory):

        self.active = 1
        self.screen = screen

        self.inventory = inventory
        self.font = pygame.font.SysFont('Arial',28)

        panel_dir = Path(__file__).resolve().parent / "animation" / "panel"
        self.panel = {
            'character': pygame.image.load(str(panel_dir / "character.png")).convert_alpha(),
            'Wheat Seeds': pygame.image.load(str(panel_dir / "wheat.png")).convert_alpha(),
            'Tomato Seeds': pygame.image.load(str(panel_dir / "tomato.png")).convert_alpha(),
        }

        for name in self.panel:
            self.panel[name] = pygame.transform.scale(self.panel[name],(100,85))

    def show(self):
        self.active *= -1

    def update(self):

        for item,quantity in self.inventory.items.items():
            print(item,quantity)

    def close(self):

        self.active = -1

    def draw(self):
        x = 20
        y = 20

        if self.active == -1:
            return

        for item,quantity in self.inventory.items.items():
            icon = self.panel.get(item)
            if icon == None:
                continue

            self.screen.blit(icon,(x,y))

            text = self.font.render(f"x{quantity}",True,"white")
            text_rect = text.get_rect(bottomright=(x + icon.get_width() - 6, y + icon.get_height() - 4))

            bg = text_rect.inflate(10,4)
            pygame.draw.rect(self.screen, (0,0,0), bg, border_radius=4)

            self.screen.blit(text,text_rect)

            x += 110