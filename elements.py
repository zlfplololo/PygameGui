from pygame import *

class button:
    def __init__(self, x, y, width, height, text, window, execute=None):
        self.rect = Rect(x, y, width, height)
        self.text = text
        self.font = font.Font(None, 30)
        self.color = (200, 200, 200)
        self.hover_color = (200, 150, 150)
        self.command = execute
        self.window = window

    def draw(self):
        mouse_pos = mouse.get_pos()
        if self.rect.collidepoint(mouse_pos):
            color = self.hover_color
        else:
            color = self.color
        draw.rect(self.window, color, self.rect)
        text_surface = self.font.render(self.text, True, (0, 0, 0))
        self.window.blit(text_surface, (self.rect.x + self.rect.width // 2 - text_surface.get_rect().width // 2, self.rect.y + self.rect.height // 2 - text_surface.get_rect().height // 2))

    def hovers(self):
        if self.rect.collidepoint(mouse.get_pos()):
            return True
        return False

class textbox:
    def __init__(self, x, y, width, height, window, text=None):
        self.rect = Rect(x, y, width, height)
        self.font = font.Font(None, 30)
        self.color = (200, 200, 200)
        self.active = False
        self.window = window
        self.text = text

    def draw(self, text=None):
        draw.rect(self.window, self.color, self.rect)
        text_surface = self.font.render(text if text != None else self.text, True, (0, 0, 0))
        self.window.blit(text_surface, (self.rect.x + self.rect.width // 2 - text_surface.get_rect().width // 2, self.rect.y + self.rect.height // 2 - text_surface.get_rect().height // 2))

class checkbox:
    def __init__(self, x, y, width, height, text, window):
        self.rect = Rect(x, y, width, height)
        self.text = text
        self.font = font.Font(None, 30)
        self.checked = True
        self.window = window

    def hovers(self):
        if self.rect.collidepoint(mouse.get_pos()):
            return True
        return False

    def draw(self):
        draw.rect(self.window, (200, 200, 200), self.rect)
        if self.checked:
            draw.line(self.window, (0, 0, 0), (self.rect.x + 5, self.rect.y + 5), (self.rect.x + self.rect.width - 5, self.rect.y + self.rect.height - 5), 2)
            draw.line(self.window, (0, 0, 0), (self.rect.x + self.rect.width - 5, self.rect.y + 5), (self.rect.x + 5, self.rect.y + self.rect.height - 5), 2)
        text_surface = self.font.render(self.text, True, (225, 225, 225))
        self.window.blit(text_surface, (self.rect.x + self.rect.width + 10, self.rect.y + self.rect.height // 2 - text_surface.get_rect().height // 2))

    def command(self):
        self.checked = not self.checked

class progressbar():
    def __init__(self, x, y, width, height, max_volume, window):
        self.rect = Rect(x, y, width, height)
        self.onevalue = width/int(max_volume)
        self.window = window
    def draw(self, value):
        draw.rect(self.window, (200, 200, 200), self.rect)
        draw.rect(self.window, (200, 0, 0), Rect(self.rect.x, self.rect.y, self.onevalue*value, self.rect.height))

class slider():
    def __init__(self, x, y, width, height, max_volume, radius, window):
        self.rect = Rect(x, y, width, height)
        self.circle = Rect(x + radius//2, y + height//2, radius, radius)
        self.radius = radius
        self.onevalue = width/int(max_volume)
        self.window = window
    
    def hovers(self):
        if self.rect.collidepoint(mouse.get_pos()):
            return True
        return False
    
    def slide(self):
        self.circle.x = mouse.get_pos()[0] - self.circle.width // 2
    
    def getvalue(self):
        return int((self.circle.x + self.circle.width//2 - self.rect.x) / self.onevalue)

    def draw(self):
        draw.rect(self.window, (200, 200, 200), self.rect)
        draw.rect(self.window, (200, 0, 0), Rect(self.rect.x, self.rect.y, self.circle.x - self.rect.x + self.circle.width//2, self.rect.height))
        draw.circle(self.window, (100, 100, 100), (self.circle.x, self.circle.y), self.radius)

class dropdown:
    def __init__(self, x, y, width, height, options, option_height, window):
        self.rect = Rect(x, y, width, height)
        self.options = options
        self.selected = 0
        self.font = font.Font(None, 30)
        self.color = (200, 200, 200)
        self.option_height = option_height
        self.active = False
        self.window = window

    def hovers(self):
        if self.rect.collidepoint(mouse.get_pos()):
            return True
        return False
    
    def command(self):
        self.active = not self.active

    def draw(self):
        draw.rect(self.window, self.color, self.rect)
        text_surface = self.font.render(self.options[self.selected], True, (0, 0, 0))
        V = self.font.render( "V", True, (0, 0, 0))
        self.window.blit(text_surface, (self.rect.x + 5, self.rect.y + self.rect.height // 2 - text_surface.get_rect().height // 2))
        self.window.blit(V, (self.rect.x + self.rect.width - V.get_width() - 10, self.rect.y + self.rect.height // 2 - text_surface.get_rect().height // 2))
        if self.active:
            for i, option in enumerate(self.options):
                option_rect = Rect(self.rect.x, self.rect.y + (i + 1) * self.option_height, self.rect.width, self.option_height)
                draw.rect(self.window, (150, 150, 150), option_rect)
                option_text_surface = self.font.render(option, True, (0, 0, 0))
                self.window.blit(option_text_surface, (option_rect.x + 5, option_rect.y + 5))
                if option_rect.collidepoint(mouse.get_pos()):
                    if mouse.get_pressed()[0]:
                        self.selected = i
                        self.active = False

button_elements = (
    button, 
    checkbox,
    dropdown
)

display_elements = (
    textbox,
    None
)

