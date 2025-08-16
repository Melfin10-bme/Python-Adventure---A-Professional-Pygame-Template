#!/usr/bin/env python3
"""
Main game module - entry point for the game application.
"""

import pygame
from pygame.locals import *

from .config import GameConfig
from .states.menu_state import MenuState
from .utils.constants import SCREEN_WIDTH, SCREEN_HEIGHT, FPS

class Game:
    """Main game class that manages the game loop and state machine."""
    
    def __init__(self):
        """Initialize the game window and states."""
        pygame.init()
        pygame.display.set_caption(GameConfig.GAME_TITLE)
        
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        self.clock = pygame.time.Clock()
        self.running = True
        self.dt = 0
        
        # State management
        self.states = {}
        self.current_state = None
        
        # Load initial state
        self.load_state('menu', MenuState(self))
    
    def load_state(self, state_name, state):
        """Load a game state."""
        self.states[state_name] = state
        if self.current_state is None:
            self.current_state = state_name
    
    def change_state(self, state_name):
        """Change to a different game state."""
        if state_name in self.states:
            self.current_state = state_name
    
    def run(self):
        """Run the main game loop."""
        while self.running:
            # Handle events
            for event in pygame.event.get():
                if event.type == QUIT:
                    self.running = False
                
                # Pass event to current state
                self.states[self.current_state].handle_event(event)
            
            # Update current state
            self.states[self.current_state].update(self.dt)
            
            # Render current state
            self.states[self.current_state].render(self.screen)
            
            pygame.display.flip()
            self.dt = self.clock.tick(FPS) / 1000  # Delta time in seconds
        
        pygame.quit()

if __name__ == "__main__":
    game = Game()
    game.run()