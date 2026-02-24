import game as game
import global_varibles 
import pygame
import pygame_data
global_varibles.run = True
pygame.init()
dict_of_pygame_images = {}
for index, file in enumerate(global_varibles.images_list.files):
    dict_of_pygame_images[f"image_{index}"] = pygame.image.load(f"pygame_image_files\\{file}")
    print(f"index {index}, {file} is saved to dict_of_pygame_images as image_{index}")
screen = pygame.display.set_mode(global_varibles.width_height)
clock = pygame.time.Clock()
pgd = pygame_data.pygamedata(pygame,screen,clock,global_varibles.width_height)
gamerino = game.game(pgd,dict_of_pygame_images)
while global_varibles.run == True:  
    gamerino.run()