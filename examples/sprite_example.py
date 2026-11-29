import pygame
from pygame_utils.sprites.Shape import Shape

pygame.init()

swidth, sheight = 720, 720

screen = pygame.display.set_mode((swidth, sheight), pygame.NOFRAME)
clock = pygame.time.Clock()
running = True
x, y = swidth//2, sheight//2
circle = Shape.Circle(x-100, 40, 10, RB=True, mass=3)
square = Shape.Square(x-30, 40, 10, RB=True, mass=2)
floor = Shape.Rectangle(x, swidth, swidth, 150, pygame.Color("blue"), RB=True, mass=1000)
circle.playerCtrler = True

while running:
    events = pygame.event.get()
    dt = clock.tick(60) / 1000

    for event in events:
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            running = False

    if not square.ElasticCollision(floor):
        square.Update(dt)
    if not circle.ElasticCollision(floor):
        circle.Update(dt)
    screen.fill(pygame.Color("cyan"))
    circle.Draw(screen)
    floor.Draw(screen)
    square.Draw(screen)

    pygame.display.flip()

pygame.quit()
