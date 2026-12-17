"""
Program Name: Space Cat vs. Space Mice
Author: Istar Hagi
Purpose: Stores all game settings, including screen size, speeds, wedge
    fleet layout, and the pathlib paths to every image and sound asset.
Starter Code Links: https://github.com/istarh03/alien_Invasion_starter
Date Updated: December 16, 2026
"""

from pathlib import Path

ASSETS = Path(__file__).parent / "Assets"


class Settings:
    """A class to store all settings for Alien Invasion."""

    def __init__(self):
        """Initialize the game's settings and asset paths."""
        # Screen settings
        self.screen_width = 1000
        self.screen_height = 700
        self.FPS = 60
        self.bg_file = ASSETS / "images" / "Starbasesnow.png"

        # Ship settings
        self.ship_speed = 5
        self.ship_limit = 3

        # Laser settings
        self.laser_image = ASSETS / "images" / "yarn_laser.png"
        self.laser_sound = ASSETS / "sound" / "cat_laser.wav"
        self.impact_sound = ASSETS / "sound" / "mouse_pop.wav"
        self.bullet_speed = 7
        self.bullet_width = 30
        self.bullet_height = 30
        self.bullets_allowed = 5

        # Alien (space mouse) settings
        self.alien_image = ASSETS / "images" / "mouse.png"
        self.alien_width = 70
        self.alien_height = 70
        self.alien_speed = 2
        self.fleet_drop_speed = 10
        # 1 means moving right, -1 means moving left
        self.fleet_direction = 1

        # Wedge fleet settings
        # Number of rows in the downward-pointing wedge. The top row holds
        # (2 * fleet_rows - 1) mice and each row below has two fewer.
        self.fleet_rows = 4
        # Gap between mice, as a multiple of the alien's width/height.
        self.fleet_spacing = 1.4