import pygame

# Initialize pygame
pygame.init()

# Create a screen
screen = pygame.display.set_mode((800, 600))

# Create a clock object
clock = pygame.time.Clock()

# Game loop
running = True
while running:
    # Handle events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Update game logic here...

    # Clear screen
    screen.fill((0, 0, 0))

    # Draw stuff here...

    pygame.display.flip()

    # Limit the loop to 60 ticks per second (60 FPS)
    clock.tick(60)

pygame.quit()
