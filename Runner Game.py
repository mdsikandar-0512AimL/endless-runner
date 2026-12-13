import pygame
from random import randint
pygame.init()
screen = pygame.display.set_mode((300, 600))
clock = pygame.time.Clock()
draw = pygame.draw.rect

lane = 1
trains = [[randint(0, 2), 300 * i] for i in range(4)]
while True:
 for e in pygame.event.get():
  if e.type == pygame.KEYDOWN:
   lane (lane + 1) % 3
 screen.fill((60, 60, 70))
 draw(screen, "gold", (lane * 100, 500, 40, 40))
 for t in trains:
  t[1] = (t[1] + 8) % 900
  draw(screen, "red", (t[0] * 100, t[1], 80, 120))
 pygame.display.flip()
 clock.tick(60)