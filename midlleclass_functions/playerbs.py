class main:
    def __init__(self, data_class_info):
        self.data_class_info = data_class_info
    def run(self):
        if self.data_class_info:
            self.data_class_info.player_position[0] += 1
            print(self.data_class_info.player_position)