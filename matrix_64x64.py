
import pygame
import math

# Display settings
WIDTH = 64
HEIGHT = 64
SCALE = 8  # Enlarge pixels on computer for preview

pygame.init()

screen = pygame.display.set_mode(
    (WIDTH * SCALE, HEIGHT * SCALE)
)
pygame.display.set_caption("64x64 Ball Physics")

clock = pygame.time.Clock()

# Ball properties
radius = 3

x = 32.0
y = 15.0

vx = 18.0       # Horizontal velocity
vy = 0.0        # Vertical velocity

gravity = 0.0   # Set to 25.0 for gravity
restitution = 1.0  # 1.0 = perfectly elastic bounce

running = True

while running:

    dt = min(clock.tick(60) / 1000.0, 0.05)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Apply gravity
    vy += gravity * dt

    # Update position
    x += vx * dt
    y += vy * dt

    # Left wall
    if x - radius < 0:
        x = radius
        vx = abs(vx) * restitution

    # Right wall
    if x + radius >= WIDTH:
        x = WIDTH - radius - 1
        vx = -abs(vx) * restitution

    # Top wall
    if y - radius < 0:
        y = radius
        vy = abs(vy) * restitution

    # Bottom wall
    if y + radius >= HEIGHT:
        y = HEIGHT - radius - 1
        vy = -abs(vy) * restitution

    # Clear screen
    screen.fill((0, 0, 0))

    # Draw ball
    pygame.draw.circle(
        screen,
        (255, 255, 255),
        (round(x * SCALE), round(y * SCALE)),
        radius * SCALE
    )

    pygame.display.flip()

pygame.quit()

import pygame
import math

# Display settings
WIDTH = 64
HEIGHT = 64
SCALE = 8  # Enlarge pixels on computer for preview

pygame.init()

screen = pygame.display.set_mode(
    (WIDTH * SCALE, HEIGHT * SCALE)
)
pygame.display.set_caption("64x64 Ball Physics")

clock = pygame.time.Clock()

# Ball properties
radius = 3

x = 32.0
y = 15.0

vx = 18.0       # Horizontal velocity
vy = 0.0        # Vertical velocity

gravity = 0.0   # Set to 25.0 for gravity
restitution = 1.0  # 1.0 = perfectly elastic bounce

running = True

while running:

    dt = min(clock.tick(60) / 1000.0, 0.05)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Apply gravity
    vy += gravity * dt

    # Update position
    x += vx * dt
    y += vy * dt

    # Left wall
    if x - radius < 0:
        x = radius
        vx = abs(vx) * restitution

    # Right wall
    if x + radius >= WIDTH:
        x = WIDTH - radius - 1
        vx = -abs(vx) * restitution

    # Top wall
    if y - radius < 0:
        y = radius
        vy = abs(vy) * restitution

    # Bottom wall
    if y + radius >= HEIGHT:
        y = HEIGHT - radius - 1
        vy = -abs(vy) * restitution

    # Clear screen
    screen.fill((0, 0, 0))

    # Draw ball
    pygame.draw.circle(
        screen,
        (255, 255, 255),
        (round(x * SCALE), round(y * SCALE)),
        radius * SCALE
    )

    pygame.display.flip()

pygame.quit()
