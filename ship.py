"""
Program Name: Space Cat vs. Space Mice
Author: Istar Hagi
Purpose: Defines the Ship class, which loads the cat ship image and manages
    its position, movement, and drawing.
Starter Code Links: https://github.com/istarh03/alien_Invasion_starter
Date Updated: December 13, 2026
"""

import pygame
from pathlib import Path


class Ship:
    """A class to manage the ship."""

    def __init__(self, ai_game):
        """Load the ship image and set its starting position.

        Args:
            ai_game: The AlienInvasion game object, used to access the
                screen and settings.
        """
        self.screen = ai_game.screen
        self.settings = ai_game.settings
        self.screen_rect = ai_game.screen.get_rect()

        self.image = pygame.image.load(Path(__file__).parent / "Assets" / "images" / "cat_ship.png").convert_alpha()
        self.image = pygame.transform.scale(self.image, (80, 87))
        self.rect = self.image.get_rect()
        self.rect.midbottom = self.screen_rect.midbottom
        self.x = float(self.rect.x)

        self.moving_right = False
        self.moving_left = False

    def update(self):
        """Move the ship based on the movement flags."""
        if self.moving_right and self.rect.right < self.screen_rect.right:
            self.x += self.settings.ship_speed
        if self.moving_left and self.rect.left > 0:
            self.x -= self.settings.ship_speed
        self.rect.x = self.x

    def center_ship(self):
        """Put the ship back at the bottom center of the screen."""
        self.rect.midbottom = self.screen_rect.midbottom
        self.x = float(self.rect.x)

    def draw(self):
        """Draw the ship at its current location."""
        self.screen.blit(self.image, self.rect)