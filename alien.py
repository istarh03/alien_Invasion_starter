"""
Program Name: Space Cat vs. Space Mice
Author: Istar Hagi
Purpose: Defines the Alien class, which represents a single enemy and
    manages its image, sideways movement, edge detection, and drawing.
Starter Code Links: https://github.com/istarh03/alien_Invasion_starter
Date Updated: December 13, 2026
"""

import pygame
from pygame.sprite import Sprite


class Alien(Sprite):
    """A class to represent a single alien in the fleet."""

    def __init__(self, ai_game):
        """Create an alien and set its starting position.

        Args:
            ai_game: The AlienInvasion game object, used to access the
                screen and settings.
        """
        super().__init__()
        self.screen = ai_game.screen
        self.settings = ai_game.settings

        image = pygame.image.load(self.settings.alien_image)
        self.image = pygame.transform.scale(
            image, (self.settings.alien_width, self.settings.alien_height))
        self.rect = self.image.get_rect()

        # Start each new alien near the top left of the screen.
        self.rect.x = self.rect.width
        self.rect.y = self.rect.height
        self.x = float(self.rect.x)

    def update(self):
        """Move the alien sideways."""
        self.x += self.settings.alien_speed * self.settings.fleet_direction
        self.rect.x = self.x

    def check_edges(self):
        """Return True if the alien is at the edge of the screen."""
        screen_rect = self.screen.get_rect()
        return self.rect.right >= screen_rect.right or self.rect.left <= 0

    def draw(self):
        """Draw the alien."""
        self.screen.blit(self.image, self.rect)