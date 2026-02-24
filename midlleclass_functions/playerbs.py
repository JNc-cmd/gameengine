class main:
    def __init__(self, data_class_info):
        self.data_class_info = data_class_info
        self.i = -self.data_class_info.jumpvelocity
    def run(self):
        if self.data_class_info :
            
            print("playerbs")
            for event in self.data_class_info.pgd.event_get:
                print(f"{event} ik")
                if event.type == self.data_class_info.pgd.pygame.KEYDOWN: 
                    if event.key == self.data_class_info.pgd.pygame.K_UP:
                        self.data_class_info.velocityxy[1] = -self.data_class_info.jumpvelocity
                if event.type == self.data_class_info.pgd.pygame.KEYUP:
                    if event.key == self.data_class_info.pgd.pygame.K_UP:
                        if -self.data_class_info.velocityxy[1] <= 0:
                            self.i += 1 
                            self.data_class_info.velocityxy[1] = self.i
                        else:
                            self.data_class_info.velocityxy[1] = 0
            self.data_class_info.velocityxy[1] += self.data_class_info.fallvelocity
                