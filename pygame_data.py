class pygamedata:
    def __init__(self,pygame,display,clock,width_height):
        self.pygame = pygame
        self.display = display
        self.clock = clock
        self.event_get = None
        self.width_height = width_height