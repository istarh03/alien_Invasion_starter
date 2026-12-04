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