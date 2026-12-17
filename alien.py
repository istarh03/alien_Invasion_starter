"""
Program Name: Space Cat vs. Space Mice
Author: Istar Hagi
Purpose: Defines the Alien class, which represents a single space mouse.
    It manages the mouse's image, sideways movement, edge detection, and
    flips the image so the mouse faces the direction it is moving.
Starter Code Links: https://github.com/istarh03/alien_Invasion_starter
Date Updated: December 16, 2026
"""

import pygame
from pygame.sprite import Sprite


class Alien(Sprite):
    """A class to represent a single space mouse in the fleet."""

    def __init__(self, ai_game):
        """Create a mouse, prepare both facing images, and set its position.

        Args:
            ai_game: The AlienInvasion game object, used to access the
                screen and settings.
        """
        super().__init__()
        self.screen = ai_game.screen
        self.settings = ai_game.settings

        image = pygame.image.load(self.settings.alien_image).convert_alpha()
        # The original mouse artwork faces left.
        self.image_left = pygame.transform.scale(
            image, (self.settings.alien_width, self.settings.alien_height))
        # Flip horizontally to get the right-facing version.
        self.image_right = pygame.transform.flip(
            self.image_left, True, False)
        self.image = self._get_facing_image()
        self.rect = self.image.get_rect()

        # Start each new alien near the top left of the screen.
        self.rect.x = self.rect.width
        self.rect.y = self.rect.height
        self.x = float(self.rect.x)

    def _get_facing_image(self):
        """Return the image that matches the fleet's current direction."""
        if self.settings.fleet_direction == 1:
            return self.image_right
        return self.image_left

    def update(self):
        """Move the mouse sideways and flip it to face its direction."""
        self.x += self.settings.alien_speed * self.settings.fleet_direction
        self.rect.x = self.x
        self.image = self._get_facing_image()

    def check_edges(self):
        """Return True if the mouse is at the edge of the screen."""
        screen_rect = self.screen.get_rect()
        return self.rect.right >= screen_rect.right or self.rect.left <= 0

    def draw(self):
        """Draw the mouse."""
        self.screen.blit(self.image, self.rect)