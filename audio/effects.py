import pygame

pygame.mixer.init()

def play_hum():
    pygame.mixer.music.load("assets/hum.wav")
    pygame.mixer.music.set_volume(0.2)
    pygame.mixer.music.play(-1)