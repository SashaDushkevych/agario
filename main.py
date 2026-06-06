from pygame import *
from random import randint
from math import hypot

init()

window = display.set_mode((1000,700))


clock = time.Clock()
run =True

my_player = [0, 0, 20]

class Food:
    def __init__(self, x, y, r, c):
        self.x = x
        self.y = y
        self.r = r
        self.c = c
    def collide_eat(self, player_x, player_y, player_radius):
        dx = self.x - player_x
        dy = self.y - player_y
        return hypot(dx, dy) <= player_radius + player_radius


food=[Food(randint(-2000, 2000), randint(-2000, 2000), 10,
           (randint(0, 255), randint(0, 255), randint(0, 255), randint(0, 255)))
           for _ in range(300)]

while run:
    for e in event.get():
        if e.type == QUIT:
            run = False
    window.fill((255,255,255))
    draw.circle(window, (0,255,0),(500,350), my_player[2])

    keys = key.get_pressed()
    if keys[K_w]:
        my_player[1] -= 5
    if keys[K_s]:
        my_player[1] += 5
    if keys[K_a]:
        my_player[0] -= 5
    if keys[K_d]:
        my_player[0] += 5

    scale = max(0.3, min(50/my_player[2], 1.5))
    to_remove = []
    for f in food:
        if f.collide_eat(my_player[0], my_player[1], my_player[2]):
            to_remove.append(f)
            my_player[2] += int(f.r * 0.7)
        sx = int((f.x - my_player[0]) * scale + 500)
        sy = int((f.y - my_player[1]) * scale + 350)
        draw.circle(window, f.c, (sx, sy), int(f.r*scale))
    for eat in to_remove:
        food.remove(eat)
    display.flip()
    clock.tick(60)