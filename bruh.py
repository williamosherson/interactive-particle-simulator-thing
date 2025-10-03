import pygame
import sys
import numpy as np
from scipy.integrate import odeint 
pygame.init()
window_width, window_height = 1440, 1440
window = pygame.display.set_mode((window_width, window_height))
pygame.display.set_caption("Move Rectangle with Mouse")
BLUE,WHITE = (0, 0, 255) , (255, 255, 255)
radius = 1
running = True
numberofplanets = 50000
S0 = 400*np.random.rand(numberofplanets,2)
S = S0
V0 = np.zeros((numberofplanets,2))
V = V0
p=1
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_q:
                running = False
            if event.key == pygame.K_r:
                S = 400*np.random.rand(numberofplanets,2)
                V = np.zeros((numberofplanets,2))
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                p= 100000000
            if event.button == 3:
                p=-10000000
            
        if event.type == pygame.MOUSEBUTTONUP:
            p=0   
             
    R = np.repeat(np.array(pygame.mouse.get_pos()).reshape(1, -1),numberofplanets,axis=0)- S
    A = p * R / np.linalg.norm(R, axis=1).reshape(-1, 1) ** 1.5
    V += 0.001*A
    S += 0.001*V 
    window.fill(WHITE)
    for i in range(numberofplanets):
        pygame.draw.circle(window, BLUE, S[i],radius)
    pygame.display.flip() # Update the display
pygame.quit() # Quit Pygame
sys.exit()
