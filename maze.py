#走迷宮
import pygame
import random
pygame.init()

# ===== 三張迷宮地圖（1 是牆，0 是路） =====
map1 = [
    [1, 1, 1, 1, 1, 1, 1],
    [1, 0, 0, 0, 1, 0, 1],
    [1, 1, 1, 0, 1, 0, 1],
    [1, 0, 0, 0, 0, 0, 1],
    [1, 0, 1, 1, 1, 1, 1],
    [1, 0, 0, 0, 0, 0, 1],
    [1, 1, 1, 1, 1, 1, 1],
]

map2 = [
    [1, 1, 1, 1, 1, 1, 1],
    [1, 0, 1, 0, 0, 0, 1],
    [1, 0, 1, 0, 1, 0, 1],
    [1, 0, 0, 0, 1, 0, 1],
    [1, 1, 1, 1, 1, 0, 1],
    [1, 0, 0, 0, 0, 0, 1],
    [1, 1, 1, 1, 1, 1, 1],
]

map3 = [
    [1, 1, 1, 1, 1, 1, 1],
    [1, 0, 0, 0, 0, 0, 1],
    [1, 1, 1, 1, 1, 0, 1],
    [1, 0, 0, 0, 1, 0, 1],
    [1, 0, 1, 0, 0, 0, 1],
    [1, 0, 1, 1, 1, 0, 1],
    [1, 1, 1, 1, 1, 1, 1],
]
maps = [map1, map2, map3]
maze = random.choice(maps)

TILE = 60
screen = pygame.display.set_mode((len(maze[0]) * TILE, len(maze) * TILE))

WALL_COLOR = (60, 60, 60)
PATH_COLOR = (230, 230, 230)


def draw_maze():
    for row in range(len(maze)):
        for col in range(len(maze[row])):
            color = WALL_COLOR if maze[row][col] == 1 else PATH_COLOR
            pygame.draw.rect(screen, color, (col * TILE, row * TILE, TILE, TILE))


running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    draw_maze()
    pygame.display.flip()

pygame.quit()