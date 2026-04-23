import pygame
import random

GRID_ROWS = 10
GRID_COLS = 10
CELL_SIZE = 50
WINDOW_WIDTH = GRID_COLS * CELL_SIZE
WINDOW_HEIGHT = GRID_ROWS * CELL_SIZE

REGENERATE_INTERVAL_MS = 5000


def generate_color_grid(rows, cols):
    return [
        [
            (
                random.randint(0, 255),
                random.randint(0, 255),
                random.randint(0, 255),
            )
            for _ in range(cols)
        ]
        for _ in range(rows)
    ]


def draw_grid(surface, color_grid):
    for row_index in range(GRID_ROWS):
        for col_index in range(GRID_COLS):
            color = color_grid[row_index][col_index]
            rect = (col_index * CELL_SIZE, row_index * CELL_SIZE, CELL_SIZE, CELL_SIZE)
            pygame.draw.rect(surface, color, rect)


def main():
    pygame.init()

    screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
    pygame.display.set_caption("Procedural Color Grid (Auto-regenerate / SPACE)")

    color_grid = generate_color_grid(GRID_ROWS, GRID_COLS)
    last_regenerate_time = pygame.time.get_ticks()

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                color_grid = generate_color_grid(GRID_ROWS, GRID_COLS)
                last_regenerate_time = pygame.time.get_ticks()

        current_time = pygame.time.get_ticks()
        if current_time - last_regenerate_time >= REGENERATE_INTERVAL_MS:
            color_grid = generate_color_grid(GRID_ROWS, GRID_COLS)
            last_regenerate_time = current_time

        screen.fill((0, 0, 0))
        draw_grid(screen, color_grid)
        pygame.display.flip()

    pygame.quit()


if __name__ == "__main__":
    main()