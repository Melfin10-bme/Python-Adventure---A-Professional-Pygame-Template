"""
Player entity module.
"""

import pygame
from pygame.math import Vector2

from ..utils.constants import BLUE, GRAVITY, GREEN, RED, SCREEN_HEIGHT, TILE_SIZE
from ..config import GameConfig

class Player(pygame.sprite.Sprite):
    """Player character class."""
    
    def __init__(self, pos):
        """
        Initialize the player.
        
        Args:
            pos (tuple): Initial position (x, y)
        """
        super().__init__()
        self.image = pygame.Surface((TILE_SIZE // 2, TILE_SIZE))
        self.image.fill(BLUE)
        self.rect = self.image.get_rect(topleft=pos)
        
        # Physics
        self.velocity = Vector2(0, 0)
        self.acceleration = Vector2(0, GRAVITY)
        self.on_ground = False
        
        # Stats
        self.health = 100
        self.speed = GameConfig.PLAYER_SPEED
        self.jump_force = GameConfig.PLAYER_JUMP_FORCE
    
    def update(self, dt):
        """Update player position and state."""
        # Apply gravity
        self.velocity.y += self.acceleration.y * dt
        
        # Update position
        self.rect.x += self.velocity.x * dt
        self.rect.y += self.velocity.y * dt
        
        # Simple ground collision
        if self.rect.bottom > SCREEN_HEIGHT:
            self.rect.bottom = SCREEN_HEIGHT
            self.on_ground = True
            self.velocity.y = 0
        else:
            self.on_ground = False
    
    def move(self, direction):
        """Move the player horizontally."""
        self.velocity.x = direction * self.speed
    
    def jump(self):
        """Make the player jump if on ground."""
        if self.on_ground:
            self.velocity.y = -self.jump_force
            self.on_ground = False
    
    def draw_debug(self, surface):
        """Draw debug information."""
        if GameConfig.DEBUG_MODE:
            pygame.draw.rect(surface, RED, self.rect, 1)
            pygame.draw.line(
                surface, GREEN, 
                self.rect.midbottom, 
                (self.rect.midbottom[0], self.rect.midbottom[1] + 20), 
                2
            )