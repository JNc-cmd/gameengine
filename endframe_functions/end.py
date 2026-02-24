import global_varibles
class main:
    def run(pgd):
        pgd.clock.tick(global_varibles.fps)
        pgd.pygame.display.update()