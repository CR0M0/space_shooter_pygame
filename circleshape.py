import pygame

# Base class for all circular, pygame sprite-based game objects.
class CircleShape(pygame.sprite.Sprite):
    # Subclasses set this to the pygame groups their instances should join.
    containers: tuple[pygame.sprite.Group, ...]

    def __init__(self, x: float, y: float, radius: float) -> None:
        # Automatically add the sprite to its subclass's configured groups.
        if hasattr(self, "containers"):
            super().__init__(*self.containers)
        else:
            super().__init__()

        # Track position and velocity in two-dimensional space.
        self.position: pygame.Vector2 = pygame.Vector2(x, y)
        self.velocity = pygame.Vector2(0, 0)
        self.radius = radius

    def draw(self, screen: pygame.Surface) -> None:
        # Subclasses must implement their own pygame rendering.
        pass

    def update(self, dt: float) -> None:
        # Subclasses must implement their own per-frame behavior.
        pass

    def collides_with(self, other: "CircleShape") -> bool:
        # Treat two objects as colliding when their circular edges overlap.
        distance: float = self.position.distance_to(other.position)

        if (distance < (self.radius + other.radius)):
            return True

        return False