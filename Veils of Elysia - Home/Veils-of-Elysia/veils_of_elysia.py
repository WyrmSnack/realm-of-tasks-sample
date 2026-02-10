import pygame
import sys
from settings import Settings


class VeilsOfElysia:
    """
    Overall class to manage game assets and behavior.
    """

    def __init__(self):
        # Initialize Pygame
        pygame.init()
        self.settings = Settings()

        # Screen dimensions
        self.screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
        self.settings.screen_width = self.screen.get_rect().width
        self.settings.screen_height = self.screen.get_rect().height

        # Game title
        pygame.display.set_caption('Veils of Elysia: Strategy Game')

        # Game clock (frame rate)
        self.clock = pygame.time.Clock()

    def run_game(self):
        """Start the main loop for the game."""
        while True:
            self._check_events()
            self._update_screen()

            # Redraw the screen during each pass thru the loop.
            self.screen.fill(self.settings.bg_color)

            # Make the most recently drawn screen visible.
            pygame.display.flip()

    # Placeholder function for drawing the game map
    def draw_map(self):
        pass

    # Handle game events like keyboard and mouse input
    def _check_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                self._check_keydown_events(event)

    def _check_keydown_events(self, event):
        """Respond to keypresses."""
        if event.key == pygame.K_q:
            sys.exit()

    def _update_screen(self):
        """Update images on the screen, and flip to the new screen."""
        self.screen.fill(self.settings.bg_color)

        # Make the most recently drawn screen visible.
        pygame.display.flip()


if __name__ == '__main__':
    # Make a game instance, and run the game
    ai = VeilsOfElysia()
    ai.run_game()
