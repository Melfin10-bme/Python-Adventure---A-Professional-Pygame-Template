# ...existing code...
from ..utils.constants import SCREEN_WIDTH, SCREEN_HEIGHT, WHITE, BLACK
from ..utils.config import GameConfig  

class MenuState:
    # ...existing code...

    def render(self, surface):
        """Render the menu."""
        surface.fill(WHITE)
        
        # Draw title
        title = self.title_font.render(GameConfig.GAME_TITLE, True, BLACK)
        title_rect = title.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 4))
        surface.blit(title, title_rect)
        
        # Draw options
        for i, option in enumerate(self.options):
            color = BLACK if i == self.selected_option else (100, 100, 100)
            text = self.option_font.render(option, True, color)
            text_rect = text.get_rect(
                center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + i * 60)
            )  # <-- Close parenthesis here
            surface.blit(text, text_rect)
# ...existing code...