"""
Main game state where gameplay occurs.
"""

import pygame
from pygame.locals import *

from ..entities.player import Player
from ..utils.constants import SCREEN_WIDTH, SCREEN_HEIGHT, WHITE

class GameState:
    """State for the main gameplay."""
    
    def __init__(self, game):
        self.game = game
        self.player = Player((SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
        self.all_sprites = pygame.sprite.Group(self.player)
        
        # Camera/viewport
        self.camera_offset = pygame.math.Vector2(0, 0)
    
    def handle_event(self, event):
        """Handle events for this state."""
        if event.type == KEYDOWN:
            if event.key == K_ESCAPE:
                self.game.change_state('pause')
            if event.key == K_SPACE:
                self.player.jump()
            if event.key == K_F3:
                GameConfig.toggle_debug()
        
        if event.type == KEYUP:
            if event.key in (K_LEFT, K_RIGHT):
                self.player.move(0)
    
    def update(self, dt):
        """Update game logic for this state."""
        keys = pygame.key.get_pressed()
        
        # Player movement
        if keys[K_LEFT]:
            self.player.move(-1)
        elif keys[K_RIGHT]:
            self.player.move(1)
        
        # Update all game objects
        self.all_sprites.update(dt)
        
        # Update camera to follow player
        self.camera_offset.x = SCREEN_WIDTH // 2 - self.player.rect.centerx
        self.camera_offset.y = SCREEN_HEIGHT // 2 - self.player.rect.centery
    
    def render(self, surface):
        """Render this state."""
        surface.fill(WHITE)
        
        # Draw all sprites with camera offset
        for sprite in self.all_sprites:
            surface.blit(
                sprite.image, 
                (sprite.rect.x + self.camera_offset.x, sprite.rect.y + self.camera_offset.y)
            )
            
            if GameConfig.DEBUG_MODE:
                sprite.draw_debug(surface)
        
        # Draw HUD
        font = pygame.font.Font(None, 36)
        health_text = font.render(f"Health: {self.player.health}", True, (0, 0, 0))
        surface.blit(health_text, (20, 20))