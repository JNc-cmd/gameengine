import sys
class main:
    def run(pgd):
        pgd.display.fill((255,255,255))
        event_get = pgd.pygame.event.get()
        pgd.event_get = event_get
        for event in event_get:
            if event.type == pgd.pygame.QUIT:
                pgd.pygame.quit()
                sys.exit()
        