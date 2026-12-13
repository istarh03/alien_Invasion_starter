"""
Program Name: Space Cat vs. Space Mice
Author: Istar Hagi
Purpose: Main game file. Creates the window, loads assets, handles input
    events, and runs the main game loop.
Starter Code Links: https://github.com/istarh03/alien_Invasion_starter
Date Updated: December 13, 2026
"""

import sys
import pygame
from settings import Settings
from game_stats import GameStats
from button import Button
from ship import Ship
from bullet import Bullet
from alien import Alien


class AlienInvasion:
    """Overall class to manage game assets and behavior."""

    def __init__(self):
        """Initialize pygame, the window, assets, sounds, and game objects."""
        pygame.init()
        pygame.mixer.init()
        self.settings = Settings()
        self.screen = pygame.display.set_mode(
            (self.settings.screen_width, self.settings.screen_height))
        pygame.display.set_caption("Space Cat vs. Space Mice - Track 2")

        self.bg = pygame.image.load(self.settings.bg_file)
        self.bg = pygame.transform.scale(
            self.bg, (self.settings.screen_width, self.settings.screen_height))

        self.laser_sound = pygame.mixer.Sound(self.settings.laser_sound)
        self.laser_sound.set_volume(0.5)

        # M2: re-enable
        # self.play_button = Button(self, "Play")
        # self.impact_sound = pygame.mixer.Sound(self.settings.impact_sound)
        # self.impact_sound.set_volume(0.5)

        self.clock = pygame.time.Clock()
        self.running = True
        self.stats = GameStats(self)
        self.ship = Ship(self)
        self.bullets = pygame.sprite.Group()
        # M2: re-enable
        # self.aliens = pygame.sprite.Group()
        # self._create_fleet()

        # Make the Play button. (Final submission: re-enable)
        # self.play_button = Button(self, "Play")
        self.stats.game_active = True

    def run_game(self):
        """Run the main game loop until the player quits."""
        while self.running:
            self._check_events()
            if self.stats.game_active:
                self.ship.update()
                self._update_bullets()
                # self._update_aliens()  # M2: re-enable
            self._update_screen()
            self.clock.tick(self.settings.FPS)

    def _start_game(self):
        """Start a fresh game."""
        self.stats.reset_stats()
        self.stats.game_active = True

        self.bullets.empty()
        self.aliens.empty()
        self._create_fleet()
        self.ship.center_ship()
        self.settings.fleet_direction = 1

        # Hide the mouse cursor while playing.
        pygame.mouse.set_visible(False)

    def _create_fleet(self):
        """Create a fleet of aliens in rows."""
        alien = Alien(self)
        alien_width, alien_height = alien.rect.size

        current_x, current_y = alien_width, alien_height
        while current_y < (self.settings.screen_height - 5 * alien_height):
            while current_x < (self.settings.screen_width - 2 * alien_width):
                self._create_alien(current_x, current_y)
                current_x += 2 * alien_width

            # Finished a row; reset x and move down to the next row.
            current_x = alien_width
            current_y += 2 * alien_height

    def _create_alien(self, x_position, y_position):
        """Create one alien at a given position and add it to the fleet."""
        new_alien = Alien(self)
        new_alien.x = x_position
        new_alien.rect.x = x_position
        new_alien.rect.y = y_position
        self.aliens.add(new_alien)

    def _update_aliens(self):
        """Check the fleet edges, then move every alien."""
        self._check_fleet_edges()
        self.aliens.update()

        # Look for aliens hitting the ship.
        if pygame.sprite.spritecollideany(self.ship, self.aliens):
            self._ship_hit()

        # Look for aliens reaching the bottom of the screen.
        self._check_aliens_bottom()

    def _check_fleet_edges(self):
        """Respond if any alien has reached an edge."""
        for alien in self.aliens.sprites():
            if alien.check_edges():
                self._change_fleet_direction()
                break

    def _change_fleet_direction(self):
        """Drop the whole fleet and change its direction."""
        for alien in self.aliens.sprites():
            alien.rect.y += self.settings.fleet_drop_speed
        self.settings.fleet_direction *= -1

    def _check_aliens_bottom(self):
        """Treat an alien reaching the bottom like the ship being hit."""
        for alien in self.aliens.sprites():
            if alien.rect.bottom >= self.settings.screen_height:
                self._ship_hit()
                break

    def _ship_hit(self):
        """Respond to the ship being hit by an alien."""
        self.stats.ships_left -= 1

        if self.stats.ships_left > 0:
            self.bullets.empty()
            self.aliens.empty()
            self._create_fleet()
            self.ship.center_ship()
            self.settings.fleet_direction = 1
            pygame.time.wait(500)
        else:
            self.stats.game_active = False
            pygame.mouse.set_visible(True)

    def _update_bullets(self):
        """Move the lasers and remove any that have left the screen."""
        self.bullets.update()
        for bullet in self.bullets.copy():
            if bullet.rect.bottom <= 0:
                self.bullets.remove(bullet)
        # self._check_bullet_alien_collisions()  # M2: re-enable

    def _check_bullet_alien_collisions(self):
        """Remove any lasers and aliens that have collided."""
        collisions = pygame.sprite.groupcollide(
            self.bullets, self.aliens, True, True)
        if collisions:
            self.impact_sound.play()

        # If the whole fleet is destroyed, start a new one.
        # if not self.aliens:
        #     self.bullets.empty()
        #     self._create_fleet()

    def _update_screen(self):
        """Redraw the background, ship, and lasers, then flip the display."""
        self.screen.blit(self.bg, (0, 0))
        self.ship.draw()
        for bullet in self.bullets.sprites():
            bullet.draw()

        # M2: re-enable
        # for alien in self.aliens.sprites():
        #     alien.draw()

        # Draw the Play button if the game is inactive. (Final: re-enable)
        # if not self.stats.game_active:
        #     self.play_button.draw_button()

        pygame.display.flip()

    def _check_events(self):
        """Respond to key presses, key releases, and window close events."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                self._check_keydown_events(event)
            elif event.type == pygame.KEYUP:
                self._check_keyup_events(event)
            # Final submission: re-enable
            # elif event.type == pygame.MOUSEBUTTONDOWN:
            #     mouse_pos = pygame.mouse.get_pos()
            #     self._check_play_button(mouse_pos)

    def _check_play_button(self, mouse_pos):
        """Start a new game when the player clicks Play."""
        if (self.play_button.rect.collidepoint(mouse_pos)
                and not self.stats.game_active):
            self._start_game()

    def _check_keydown_events(self, event):
        """Respond to key presses: move, fire, or quit."""
        if event.key == pygame.K_RIGHT:
            self.ship.moving_right = True
        elif event.key == pygame.K_LEFT:
            self.ship.moving_left = True
        elif event.key == pygame.K_SPACE:
            self._fire_bullet()
        elif event.key == pygame.K_q:
            self.running = False
            pygame.quit()
            sys.exit()

    def _check_keyup_events(self, event):
        """Respond to key releases by stopping ship movement."""
        if event.key == pygame.K_RIGHT:
            self.ship.moving_right = False
        elif event.key == pygame.K_LEFT:
            self.ship.moving_left = False

    def _fire_bullet(self):
        """Create a new laser and play the sound."""
        if (self.stats.game_active
                and len(self.bullets) < self.settings.bullets_allowed):
            new_bullet = Bullet(self)
            self.bullets.add(new_bullet)
            self.laser_sound.play()


if __name__ == '__main__':
    ai = AlienInvasion()
    ai.run_game()