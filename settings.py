class Settings:
    """A class to store all settings for Alien Invasion."""

    def __init__(self):
        # Screen settings
        self.screen_width = 1000
        self.screen_height = 700
        self.FPS = 60
        self.bg_file = 'Assets/images/Starbasesnow.png'

        # Ship settings
        self.ship_speed = 5

        # Laser settings
        self.laser_image = 'Assets/images/laserBlast.png'
        self.laser_sound = 'Assets/sound/laser.mp3'
        self.bullet_speed = 7
        self.bullet_width = 20
        self.bullet_height = 50
        self.bullets_allowed = 5