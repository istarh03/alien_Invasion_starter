"""
Program Name: Space Cat vs. Space Mice
Author: Istar Hagi
Purpose: Defines the GameStats class, which tracks game statistics such as
    ships remaining and whether the game is currently active.
Starter Code Links: https://github.com/istarh03/alien_Invasion_starter
Date Updated: December 13, 2026
"""


class GameStats:
    """Track statistics for Alien Invasion."""

    def __init__(self, ai_game):
        """Initialize statistics.

        Args:
            ai_game: The AlienInvasion game object, used to access settings.
        """
        self.settings = ai_game.settings
        self.reset_stats()
        # The game starts inactive, so the Play button shows first.
        self.game_active = False

    def reset_stats(self):
        """Reset the stats that can change during the game."""
        self.ships_left = self.settings.ship_limit