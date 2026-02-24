class main:
    def __init__(self, data_class_info):
        self.data_class_info = data_class_info
    def run(self):
        if self.data_class_info:
            self.data_class_info.player_position[0] += self.data_class_info.velocityxy[0]
            self.data_class_info.player_position[1] += self.data_class_info.velocityxy[1]
            print(f"velocityxy: {self.data_class_info.velocityxy}, player_position: {self.data_class_info.player_position}")
            