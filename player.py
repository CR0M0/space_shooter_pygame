from circleshape import CircleShape
from constants import PLAYER_RADIUS, LINE_WIDTH, PLAYER_TURN_SPEED, PLAYER_SPEED, PLAYER_SHOOT_SPEED, PLAYER_SHOOT_COOLDOWN_SECONDS
import pygame
from shot import Shot

class Player(CircleShape):
    # Create the player at the given position with a configured radius.
    def __init__(self, x: float, y: float) -> None:
        super().__init__(x,y,PLAYER_RADIUS)
        self.rotation: float = 0.0
        self.shoot_timer: float = 0

    def triangle(self) -> list[pygame.Vector2]:
        # Calculate the triangle's points from forward and right-facing vectors.
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]

    def draw(self, screen: pygame.Surface):
        # Render the player as a triangular outline.
        pygame.draw.polygon(screen, "white", self.triangle(), LINE_WIDTH)

    def rotate(self, dt: float)-> None:
        # Add or subtract from the player's facing angle.
         self.rotation += PLAYER_TURN_SPEED * dt

    def update(self, dt: float) -> None:
        # Read keyboard state once per frame and apply matching actions.
        keys = pygame.key.get_pressed()

        # Rotate left or right with either arrow keys or A/D.
        if keys[pygame.K_a] or keys[pygame.K_LEFT]:
            self.rotate(-dt)
            
        if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
            self.rotate(dt)

        # Move forward or backward in the direction the player faces.
        if keys[pygame.K_w] or keys[pygame.K_UP]:
            self.move(dt)
                    
        if keys[pygame.K_s] or keys[pygame.K_DOWN]:
            self.move(-dt)

        # Count down the firing cooldown independently of key presses.
        self.shoot_timer -= dt
        if keys[pygame.K_SPACE]:
                    self.shoot()

        

    def move(self, dt) -> None:
        # Convert the facing direction into a scaled frame-rate-independent movement.
        unit_vector = pygame.Vector2(0, 1)
        rotated_vector = unit_vector.rotate(self.rotation)
        rotated_with_speed_vector = rotated_vector * PLAYER_SPEED * dt
        self.position += rotated_with_speed_vector

    def shoot(self):

        # Prevent another shot until the cooldown timer reaches zero.
        if (self.shoot_timer > 0):
             return
        else:
             self.shoot_timer = PLAYER_SHOOT_COOLDOWN_SECONDS

        # Spawn a shot at the player's position.
        shot = Shot(self.position.x, self.position.y)

        # Launch the shot in the direction the player is currently facing.
        unit_vector = pygame.Vector2(0, 1)
        rotated_vector = unit_vector.rotate(self.rotation)
        shot.velocity = rotated_vector * PLAYER_SHOOT_SPEED


