from pathlib import Path

ASSETS = Path(__file__).parent / "Assets"


class Settings:
    """A class to store all settings for Alien Invasion."""
    def __init__(self):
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
        self.impact_sound = ASSETS / "sound" / "impactSound.mp3"
        self.bullet_speed = 7
        self.bullet_width = 30
        self.bullet_height = 30
        self.bullets_allowed = 5

        # Alien settings
        self.alien_image = ASSETS / "images" / "enemy_4.png"
        self.alien_width = 60
        self.alien_height = 60
        self.alien_speed = 2
        self.fleet_drop_speed = 10
        # 1 means moving right, -1 means moving left
        self.fleet_direction = 1