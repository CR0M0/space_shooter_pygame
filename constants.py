# Window dimensions in pixels.
SCREEN_WIDTH: int = 1280
SCREEN_HEIGHT: int = 720

# Radius and movement settings for the player.
PLAYER_RADIUS: int = 20
PLAYER_TURN_SPEED: int = 300
PLAYER_SPEED: int = 200

# Asteroid size, spawn, and line-drawing settings.
ASTEROID_MIN_RADIUS: int = 20
ASTEROID_KINDS: int = 3
ASTEROID_SPAWN_RATE_SECONDS: float = 0.8
ASTEROID_MAX_RADIUS: int = ASTEROID_MIN_RADIUS * ASTEROID_KINDS
LINE_WIDTH: int = 2

# Shot size and player firing settings.
SHOT_RADIUS: int = 5
PLAYER_SHOOT_SPEED: int = 500
PLAYER_SHOOT_COOLDOWN_SECONDS: float = 0.3