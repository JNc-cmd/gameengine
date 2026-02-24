class dataclassinfo:
    def __init__(self,pgd,images):
        self.pgd = pgd
        self.player_images = images
        self.velocityxy = [0,0]
        self.player_position = [0,-1000]
        self.fallvelocity = 0.5
        self.jumpvelocity = 10
        self.camera_position = [0,0]