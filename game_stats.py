class GameStats:
    """Track statistics for Alien Invasion."""

    def __init__(self, ai_game):
        self.settings = ai_game.settings
        self.reset_stats()
        # The game starts inactive, so the Play button shows first.
        self.game_active = False

    def reset_stats(self):
        """Reset the stats that can change during the game."""
        self.ships_left = self.settings.ship_limit