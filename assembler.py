from elements import *

class guiaseembly:
    def __init__(self):
        self.buttons = []
        self.displays = []
    def symif(self, c, o):
        class makeup:
            def hovers(*kwargs): return False
            def draw(*kwargs): pass
            def command(*kwargs): pass
        if c(): return o 
        else: makeup
    def append(self, condition, element):
        if element.__class__ in button_elements:
            self.buttons.append(lambda: self.symif(condition, element))
        if element.__class__ in display_elements:
            self.displays.append(lambda: self.symif(condition, element))
    def draw(self):
        for b in self.buttons:
            b().draw()
        for d in self.displays:
            d().draw()
    def command(self):
        for b in self.buttons:
            if b().hovers(): b().command()


if __name__ == "__main__":
    init()

    window = display.set_mode((500,500))
    
    menu = guiaseembly()
    menu.append(lambda: True, button(0,0,100, 100, "black", window, lambda:print("les noir")))
    menu.append(lambda: True, button(100,0,100, 100, "white", window, lambda:print("les blanc")))
    menu.append(lambda: True, dropdown(200, 0, 100, 33, ["le noir", "le blanc"], 33, window))
    menu.append(lambda: True, textbox(300, 0, 200, 50, window, "lead poisoning")) # Ah, yes, lead poisoning
    #TODO aquire lead poisoning
    #TODO remove the comment above
    #TODO not follow the comment above
    #the sentence below is true
    #the sentence above is false
    run = 1
    while run:
        window.fill((255,255,255))
        menu.draw()
        for e in event.get():
            if e.type == QUIT:
                run = 0
            if e.type == MOUSEBUTTONDOWN:
                menu.command()
        display.update()