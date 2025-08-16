"""
Game configuration settings.
"""

class GameConfig:
    """Static game configuration settings."""
    
    GAME_TITLE = "Python Adventure"
    DEBUG_MODE = False
    
    # Player settings
    PLAYER_SPEED = 300  # pixels per second
    PLAYER_JUMP_FORCE = 500
    
    # Physics
    GRAVITY = 980  # pixels per second squared
    
    @staticmethod
    def toggle_debug():
        """Toggle debug mode."""
        GameConfig.DEBUG_MODE = not GameConfig.DEBUG_MODE