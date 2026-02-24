class main:
    def __init__(self, data_class_info):
        self.data_class_info = data_class_info
    def run(self):
        if self.data_class_info:
            self.data_class_info.camera_position[0] = self.data_class_info.player_position[0] - (self.data_class_info.pgd.width_height[0] / 2)
            self.data_class_info.camera_position[1] = self.data_class_info.player_position[1] - (self.data_class_info.pgd.width_height[1] / 2)
            # Get image for centering calculations
            image = self.data_class_info.player_images["image_0"]
            image.convert_alpha() 
            img_width, img_height = image.get_size()
            # Calculate center position accounting for image size
            center_x = (self.data_class_info.pgd.width_height[0] / 2) - (img_width / 2)
            center_y = (self.data_class_info.pgd.width_height[1] / 2) - (img_height / 2)
            self.data_class_info.pgd.display.blit(image, (center_x, self.data_class_info.player_position[1] + center_y))