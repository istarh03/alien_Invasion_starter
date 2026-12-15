"""
Program Name: Space Cat vs. Space Mice
Author: Istar Hagi
Purpose: Defines the Button class, which builds and draws a clickable
    button (such as Play) centered on the screen.
Starter Code Links: https://github.com/istarh03/alien_Invasion_starter
Date Updated: December 13, 2026
"""

import pygame


class Button:
    """A class to build a button for the game."""

    def __init__(self, ai_game, msg):
        """Initialize the button's attributes.

        Args:
            ai_game: The AlienInvasion game object, used to access the screen.
            msg: The text to display on the button.
        """
        self.screen = ai_game.screen
        self.screen_rect = self.screen.get_rect()

        # Button size and colors
        self.width, self.height = 200, 50
        self.button_color = (0, 135, 0)
        self.text_color = (255, 255, 255)
        self.font = pygame.font.SysFont(None, 48)

        # Center the button on the screen.
        self.rect = pygame.Rect(0, 0, self.width, self.height)
        self.rect.center = self.screen_rect.center

        self._prep_msg(msg)

    def _prep_msg(self, msg):
        """Turn the message into a rendered image, centered on the button."""
        self.msg_image = self.font.render(
            msg, True, self.text_color, self.button_color)
        self.msg_image_rect = self.msg_image.get_rect()
        self.msg_image_rect.center = self.rect.center

    def draw_button(self):
        """Draw the button, then draw the message on it."""
        self.screen.fill(self.button_color, self.rect)
        self.screen.blit(self.msg_image, self.msg_image_rect)