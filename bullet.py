import pygame
from pygame.sprite import Sprite


class Bullet(Sprite):
    """A class to manage lasers fired from the ship."""

    def __init__(self, ai_game):
        super().__init__()
        self.screen = ai_game.screen
        self.settings = ai_game.settings

        image = pygame.image.load(self.settings.laser_image)
        self.image = pygame.transform.scale(
            image, (self.settings.bullet_width, self.settings.bullet_height))
        self.rect = self.image.get_rect()
        self.rect.midtop = ai_game.ship.rect.midtop
        self.y = float(self.rect.y)

    def update(self):
        """Move the laser up the screen."""
        self.y -= self.settings.bullet_speed
        self.rect.y = self.y

    def draw(self):
        """Draw the laser."""
        self.screen.blit(self.image, self.rect)