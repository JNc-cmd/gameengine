class main:
    def __init__(self, data_class_info):
        self.data_class_info = data_class_info
    def run(self):
        if self.data_class_info:
            self.data_class_info.player_position[0] += self.data_class_info.velocityxy[0]
            self.data_class_info.player_position[1] += self.data_class_info.velocityxy[1]