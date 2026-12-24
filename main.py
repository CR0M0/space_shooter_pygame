import pygame

# Game settings and the classes used to create and manage game objects.
from constants import SCREEN_HEIGHT, SCREEN_WIDTH
from logger import log_state, log_event
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot

import sys


def main():
    # Report the pygame version and configured window size when the game starts.
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    # Initialize pygame's modules before creating the window or other resources.
    pygame.init()

    # Create the game window and a clock used to control frame timing.
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    # Store the seconds elapsed since the previous frame for movement updates.
    dt: float = 0.0

    # Sprite groups separate objects that need updates from objects that need drawing.
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()

    # Assign shared groups so new Player instances are added to both automatically.
    Player.containers = (updatable, drawable)

    # Start the player at the center of the screen.
    player = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2) 

    # Create a dedicated group for collision checks involving asteroids.
    asteroids = pygame.sprite.Group()
    # Asteroids need to update and be drawn in addition to participating in collisions.
    Asteroid.containers = (asteroids, updatable, drawable)

    # The asteroid field updates continuously and creates new asteroids over time.
    AsteroidField.containers = updatable
    asteroid_field = AsteroidField()

    # Keep shots in their own group for update, drawing, and collision handling.
    shots = pygame.sprite.Group()
    Shot.containers = (shots, updatable, drawable)
    

    while True:
        # Record the current game state before processing this frame.
        log_state()

        # Handle window events; closing the window exits the main loop.
        for event in pygame.event.get():
            if (event.type == pygame.QUIT):
                return

        # Clear the previous frame to a black background.
        screen.fill("black")

        # Update every updatable object using the time elapsed since the last frame.
        updatable.update(dt)

        # End the game if an asteroid collides with the player.
        for asteroid in asteroids:
            if asteroid.collides_with(player):
                log_event("player_hit")
                print("Game over!")
                sys.exit()

        # Check each shot against every asteroid for projectile collisions.
        for shot in shots:
            for asteroid in asteroids:
                if asteroid.collides_with(shot):
                    log_event("asteroid_shot")
                    # Split the asteroid and remove the shot that hit it.
                    asteroid.split()
                    shot.kill()

        # Draw all current drawable sprites onto the screen.
        for sprite in drawable:
            sprite.draw(screen)

        # Present the newly drawn frame and wait until the next 60 FPS tick.
        pygame.display.flip()

        # Convert elapsed milliseconds to seconds for frame-rate-independent updates.
        dt = clock.tick(60) / 1000
    

if __name__ == "__main__":
    main()
