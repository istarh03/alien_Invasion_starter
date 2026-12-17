"""
Program Name: Space Cat vs. Space Mice
Author: Istar Hagi
Purpose: Main game file. Creates the window, loads assets, handles input
    events, runs the main game loop, and coordinates the ship, lasers, and
    the wedge-shaped mouse fleet.
Starter Code Links: https://github.com/istarh03/alien_Invasion_starter
Date Updated: December 16, 2026
"""

import sys
import pygame
from settings import Settings
from game_stats import GameStats
from button import Button
from ship import Ship
from bullet import Bullet
from alien_fleet import AlienFleet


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
        self.impact_sound = pygame.mixer.Sound(self.settings.impact_sound)
        self.impact_sound.set_volume(0.5)

        self.clock = pygame.time.Clock()
        self.running = True
        self.stats = GameStats(self)
        self.ship = Ship(self)
        self.bullets = pygame.sprite.Group()
        self.fleet = AlienFleet(self)

        # Final submission: re-enable the Play button.
        # self.play_button = Button(self, "Play")
        self.stats.game_active = True

    def run_game(self):
        """Run the main game loop until the player quits."""
        while self.running:
            self._check_events()
            if self.stats.game_active:
                self.ship.update()
                self._update_bullets()
                self._update_aliens()
            self._update_screen()
            self.clock.tick(self.settings.FPS)

    def _reset_game(self):
        """Restart the round: reset stats, lasers, ship, and the fleet."""
        self.stats.reset_stats()
        self.bullets.empty()
        self.fleet.create_fleet()
        self.ship.center_ship()
        self.settings.fleet_direction = 1

    def _update_aliens(self):
        """Move the fleet and respond to it hitting the ship or the bottom."""
        self.fleet.update()
        if (self.fleet.check_ship_collision(self.ship)
                or self.fleet.check_bottom()):
            self._ship_hit()

    def _ship_hit(self):
        """Respond to the ship being hit by a mouse."""
        self.stats.ships_left -= 1

        if self.stats.ships_left > 0:
            self.bullets.empty()
            self.fleet.create_fleet()
            self.ship.center_ship()
            self.settings.fleet_direction = 1
            pygame.time.wait(500)
        else:
            # No Play button yet (final submission), so restart the round.
            self._reset_game()

    def _update_bullets(self):
        """Move the lasers, remove off-screen ones, and check for hits."""
        self.bullets.update()
        for bullet in self.bullets.copy():
            if bullet.rect.bottom <= 0:
                self.bullets.remove(bullet)
        self._check_bullet_alien_collisions()

    def _check_bullet_alien_collisions(self):
        """Remove hit lasers and mice, play the pop sound, and spawn waves."""
        if self.fleet.check_bullet_collisions(self.bullets):
            self.impact_sound.play()

        # If the whole fleet is destroyed, start a new wedge.
        if self.fleet.is_empty():
            self.bullets.empty()
            self.fleet.create_fleet()
            self.settings.fleet_direction = 1

    def _update_screen(self):
        """Redraw the background, ship, lasers, and fleet, then flip."""
        self.screen.blit(self.bg, (0, 0))
        self.ship.draw()
        for bullet in self.bullets.sprites():
            bullet.draw()
        self.fleet.draw()

        # Final submission: draw the Play button when the game is inactive.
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
            # Final submission: re-enable the Play button click.
            # elif event.type == pygame.MOUSEBUTTONDOWN:
            #     mouse_pos = pygame.mouse.get_pos()
            #     self._check_play_button(mouse_pos)

    # Final submission: re-enable the Play button check.
    # def _check_play_button(self, mouse_pos):
    #     """Start a new game when the player clicks Play."""
    #     if (self.play_button.rect.collidepoint(mouse_pos)
    #             and not self.stats.game_active):
    #         self.stats.game_active = True
    #         self._reset_game()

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