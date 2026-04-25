import pygame


class Button:
    def __init__(self, x, y, width, height, text, color, hover_color, text_color=(255, 255, 255)):
        self.original_rect = pygame.Rect(x, y, width, height)
        self.rect = self.original_rect.copy()
        self.text = text
        self.color = color
        self.hover_color = hover_color
        self.text_color = text_color
        self.hovered = False

    def draw(self, surface, font):
        color = self.hover_color if self.hovered else self.color
        if self.hovered:
            glow = pygame.Surface((self.rect.w + 14, self.rect.h + 14), pygame.SRCALPHA)
            pygame.draw.rect(glow, (255, 255, 180, 80), (0, 0, glow.get_width(), glow.get_height()), border_radius=14)
            surface.blit(glow, (self.rect.x - 7, self.rect.y - 7))
        pygame.draw.rect(surface, color, self.rect, border_radius=10)
        pygame.draw.rect(surface, (50, 50, 50), self.rect, border_radius=10, width=2)
        text_surface = font.render(self.text, True, self.text_color)
        text_rect = text_surface.get_rect(center=self.rect.center)
        surface.blit(text_surface, text_rect)

    def update(self, mouse_pos, scale_x=1.0, scale_y=1.0):
        self.rect = pygame.Rect(
            int(self.original_rect.x * scale_x),
            int(self.original_rect.y * scale_y),
            int(self.original_rect.width * scale_x),
            int(self.original_rect.height * scale_y),
        )
        self.hovered = self.rect.collidepoint(mouse_pos)

    def is_clicked(self, event):
        try:
            if not hasattr(event, 'type'):
                return False
            if event.type != pygame.MOUSEBUTTONDOWN:
                return False
            if hasattr(event, 'button') and event.button != 1:
                return False
            if not hasattr(event, 'pos'):
                return False
            try:
                if self.rect.collidepoint(event.pos):
                    return True
            except Exception:
                pass
            try:
                surf = pygame.display.get_surface()
                if surf:
                    sw, sh = surf.get_size()
                    scale_x = float(sw) / float(900) if 900 else 1.0
                    scale_y = float(sh) / float(700) if 700 else 1.0
                    ox = int(event.pos[0] / (scale_x or 1.0))
                    oy = int(event.pos[1] / (scale_y or 1.0))
                    return self.original_rect.collidepoint((ox, oy))
            except Exception:
                pass
            return False
        except Exception:
            return False
