import sys
class main:
    def run(pgd):
        pgd.display.fill((255,255,255))
        for event in pgd.pygame.event.get():
            if event.type == pgd.pygame.QUIT:
                pgd.pygame.quit()
                sys.exit()
        