import pygame

from pathlib import Path

class Panel:

    def __init__(self,screen,inventory):

        self.active = 1
        self.screen = screen

        x,y = 85,85

        self.inventory = inventory

        self.font = pygame.font.SysFont('Arial',28)
        self.title_font = pygame.font.SysFont('Arial', 40)
        self.help_font = pygame.font.SysFont('Arial', 24)

        panel_dir = Path(__file__).resolve().parent / "animation" / "panel"

        def load(name):
            img = pygame.image.load(str(panel_dir / name)).convert_alpha()
            return pygame.transform.scale(img,(x,y))

        self.panel = {
            'character': pygame.transform.scale(pygame.image.load(str(panel_dir / "character.png")).convert_alpha(),(x,y)),
            'Wheat Seeds': pygame.transform.scale(pygame.image.load(str(panel_dir / "wheat.png")).convert_alpha(),(x,y)),
            'Tomato Seeds': pygame.transform.scale(pygame.image.load(str(panel_dir / "tomato.png")).convert_alpha(),(x,y)),
        }

        self.coin_icon = load("coin.png")
        self.purse_icon = pygame.transform.scale(pygame.image.load(str(panel_dir / "purse.png")).convert_alpha(),(x+50,y+50))
        self.book_icon = pygame.transform.scale(pygame.image.load(str(panel_dir / "book.png")).convert_alpha(),(x+60,y+60))
        self.water_icon = load("water.png")


        # creating their rects :>
        self.purse_rect = self.purse_icon.get_rect(topleft=(20,20))
        self.book_rect = self.book_icon.get_rect(topright=(self.screen.get_width() - 20,20))

        # help window
        self.help_open = False
        self.help_rect = pygame.Rect(0,0,700,430)
        self.help_rect.center = self.screen.get_rect().center
        self.help_close = pygame.Rect(self.help_rect.right - 45, self.help_rect.top + 15,30,30)

        self.help_lines = [
            "W / A / S / D or arrow keys - move",
            "Q - swing axe",
            "E - swing hoe (or open the shop when near it)",
            "1 / 2 - choose wheat or tomato seeds",
            "F - plant a seed    G - harvest a grown crop",
            "Z - show / hide your info bar    Esc - close windows",
            "",
            "Buy seeds at the shop and grow crops to sell them and earn coins.",
        ]


    def show(self):
        self.active *= -1

    def close(self):

        self.active = -1

    def handle_event(self, event):

        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            self.help_open = False

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:

            if self.help_open and self.help_close.collidepoint(event.pos):
                self.help_open = False

            elif self.book_rect.collidepoint(event.pos):
                self.help_open = not self.help_open

            elif self.active == -1 and self.purse_rect.collidepoint(event.pos):
                self.active = 1 # clciking the purse >>> info bar

    def draw_badge(self,icon,x,y,text):
        # Draw an icon with a small text label in its bottom-right corner.
        self.screen.blit(icon, (x,y))

        label = self.font.render(text, True, 'white')
        label_rect= label.get_rect(bottomright=(x + icon.get_width() - 6, y + icon.get_height() - 4))

        pygame.draw.rect(self.screen, (0,0,0), label_rect.inflate(10,4), border_radius=4)
        self.screen.blit(label, label_rect)

    def draw(self,selected=None):

        # making the book always be visible
        self.screen.blit(self.book_icon, self.book_rect)

        if self.active == -1:
            self.screen.blit(self.purse_icon, self.purse_rect)

        else:
            x = 20
            y = 20

            for item,quantity in self.inventory.items.items():
                icon = self.panel.get(item)
                if icon == None:
                    continue

                self.draw_badge(icon,x,y,f"x{quantity}")

                if item == selected:
                    box = pygame.Rect(x,y, icon.get_width(), icon.get_height()).inflate(10,10)
                    pygame.draw.rect(self.screen,(255,220,70),box,3,border_radius=6)
                x += 110

            self.draw_badge(self.coin_icon,x,y,str(self.inventory.coins))
            x += 110

            self.screen.blit(self.water_icon, (x,y))

        if self.help_open:
            self.draw_help()

    def draw_help(self):

        overlay = pygame.Surface(self.screen.get_size(),pygame.SRCALPHA)
        overlay.fill((0,0,0,150))
        self.screen.blit(overlay,(0,0))

        pygame.draw.rect(self.screen, (75,55,40), self.help_rect, border_radius=12)
        pygame.draw.rect(self.screen, (220,190,130), self.help_rect, 4, border_radius=12)

        title = self.title_font.render("HOW TO PLAY", True, (255,230,170))
        self.screen.blit(title, (self.help_rect.x + 25,self.help_rect.y + 15))

        pygame.draw.rect(self.screen, (160,60,60), self.help_close, border_radius=5)
        x_text = self.font.render("X",True,"white")
        self.screen.blit(x_text, x_text.get_rect(center=self.help_close.center))

        for i, line in enumerate(self.help_lines):
            text = self.help_font.render(line,True,"white")
            self.screen.blit(text,(self.help_rect.x + 25,self.help_rect.y + 85 + i * 40))