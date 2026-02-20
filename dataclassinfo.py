class dataclassinfo:
    def __init__(self):
        self.player_position = (0,0)
    def save_data_class_info_player_position(self, new_player_pos:tuple[int,int]):
        self.player_position = new_player_pos