"""
Program Name: Space Cat vs. Space Mice
Author: Istar Hagi
Purpose: Defines the AlienFleet class, which builds the space mice into a
    downward-pointing wedge formation (instead of a grid) and manages their
    movement, edge bouncing, and collisions.
Starter Code Links: https://github.com/istarh03/alien_Invasion_starter
Date Updated: December 16, 2026
"""

import pygame
from alien import Alien


class AlienFleet:
    """Build and manage a wedge-shaped fleet of space mice."""

    def __init__(self, ai_game):
        """Create the fleet group and build the first wedge.

        Args:
            ai_game: The AlienInvasion game object, used to access the
                screen and settings and to build each Alien.
        """
        self.game = ai_game
        self.settings = ai_game.settings
        self.screen = ai_game.screen
        self.aliens = pygame.sprite.Group()
        self.create_fleet()

    def create_fleet(self):
        """Build a downward-pointing wedge: wide on top, one mouse at the tip.

        With fleet_rows = 4 the rows hold 7, 5, 3, and 1 mice. Each row is
        centered on the screen so the formation forms a triangle.
        """
        self.aliens.empty()

        alien_width = self.settings.alien_width
        alien_height = self.settings.alien_height
        step_x = alien_width * self.settings.fleet_spacing
        step_y = alien_height * self.settings.fleet_spacing
        center_x = self.settings.screen_width / 2
        rows = self.settings.fleet_rows

        for row in range(rows):
            count = 2 * (rows - row) - 1
            y_position = alien_height + row * step_y
            for index in range(count):
                offset = index - (count - 1) / 2
                x_position = center_x + offset * step_x - alien_width / 2
                self._create_alien(x_position, y_position)

    def _create_alien(self, x_position, y_position):
        """Create one mouse at a given position and add it to the fleet."""
        new_alien = Alien(self.game)
        new_alien.x = x_position
        new_alien.rect.x = x_position
        new_alien.rect.y = y_position
        self.aliens.add(new_alien)

    def update(self):
        """Check the fleet edges, then move every mouse."""
        self._check_edges()
        self.aliens.update()

    def _check_edges(self):
        """Drop and reverse the fleet if any mouse has reached an edge."""
        for alien in self.aliens.sprites():
            if alien.check_edges():
                self._change_direction()
                break

    def _change_direction(self):
        """Drop the whole fleet and reverse its direction."""
        for alien in self.aliens.sprites():
            alien.rect.y += self.settings.fleet_drop_speed
        self.settings.fleet_direction *= -1

    def check_ship_collision(self, ship):
        """Return True if any mouse is touching the ship."""
        return pygame.sprite.spritecollideany(ship, self.aliens) is not None

    def check_bottom(self):
        """Return True if any mouse has reached the bottom of the screen."""
        for alien in self.aliens.sprites():
            if alien.rect.bottom >= self.settings.screen_height:
                return True
        return False

    def check_bullet_collisions(self, bullets):
        """Remove lasers and mice that collide; return True if any hit."""
        collisions = pygame.sprite.groupcollide(
            bullets, self.aliens, True, True)
        return bool(collisions)

    def is_empty(self):
        """Return True if every mouse has been destroyed."""
        return len(self.aliens) == 0

    def draw(self):
        """Draw every mouse in the fleet."""
        for alien in self.aliens.sprites():
            alien.draw()