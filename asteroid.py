import pygame
from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS, ASTEROID_MAX_RADIUS
from logger import log_event
import random

class Asteroid(CircleShape):

    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt) -> None:
        self.position +=  (self.velocity * dt)

    def split(self) -> None:
        self.kill()

        if (self.radius < ASTEROID_MIN_RADIUS):
            return
        else:
            log_event("asteroid_split")
            random_angle: float = random.uniform(20, 50)
            rotaion_asteroid1: pygame.Vector2 = self.velocity.rotate(random_angle)
            rotaion_asteroid2: pygame.Vector2 = self.velocity.rotate(-random_angle)

            self.radius -= ASTEROID_MIN_RADIUS

            split_asteroid1 = Asteroid(self.position.x, self.position.y, self.radius)
            split_asteroid2 = Asteroid(self.position.x, self.position.y, self.radius)

            split_asteroid1.velocity = rotaion_asteroid1 * 1.2
            split_asteroid2.velocity = rotaion_asteroid2 * 1.2
                        
                        


    