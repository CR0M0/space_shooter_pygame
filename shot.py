from circleshape import CircleShape
from constants import SHOT_RADIUS
import pygame

class Shot(CircleShape):

    # Create a projectile at the specified position.
    def __init__(self, x, y):
        super().__init__(x, y, SHOT_RADIUS)

    def draw(self, screen: pygame.Surface) -> None:
        # Draw the shot as a white filled circle.
        pygame.draw.circle(screen, "white", self.position, self.radius, SHOT_RADIUS)

    def update(self, dt) -> None:
        # Move the shot according to its velocity and elapsed time.
        self.position +=  (self.velocity * dt)  