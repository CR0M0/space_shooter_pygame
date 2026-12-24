import pygame
from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS, ASTEROID_MAX_RADIUS
from logger import log_event
import random

class Asteroid(CircleShape):

    # Create an asteroid with the given position and size.
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen: pygame.Surface) -> None:
        # Render a white circular asteroid.
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt) -> None:
        # Move in the asteroid's velocity direction between frames.
        self.position +=  (self.velocity * dt)

    def split(self) -> None:
        # Remove the current asteroid before creating any smaller pieces.
        self.kill()

        # Small asteroids disappear completely instead of splitting again.
        if (self.radius <= ASTEROID_MIN_RADIUS):
            return
        else:
            log_event("asteroid_split")
            # Use nearby but distinct angles to send the pieces in different directions.
            random_angle: float = random.uniform(20, 50)
            rotaion_asteroid1: pygame.Vector2 = self.velocity.rotate(random_angle)
            rotaion_asteroid2: pygame.Vector2 = self.velocity.rotate(-random_angle)

            # Reduce the radius to produce the next asteroid size.
            self.radius -= ASTEROID_MIN_RADIUS

            # Create both pieces at the destroyed asteroid's position.
            split_asteroid1 = Asteroid(self.position.x, self.position.y, self.radius)
            split_asteroid2 = Asteroid(self.position.x, self.position.y, self.radius)

            # Give both pieces a slightly faster, diverging velocity.
            split_asteroid1.velocity = rotaion_asteroid1 * 1.2
            split_asteroid2.velocity = rotaion_asteroid2 * 1.2
                        
                        


    