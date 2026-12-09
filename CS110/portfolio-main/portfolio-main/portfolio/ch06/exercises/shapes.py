import pygame.draw

pygame.init()
screen = pygame.display.set_mode((800, 600))

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill("lightblue")
    # Draw the snowman
    # pygame.draw.circle(screen, color, center, radius, width)
    pygame.draw.circle(screen, "white", [400, 450], 100, 0)  # Body
    pygame.draw.circle(screen, "white", [400, 300], 75, 0)  # Middle
    pygame.draw.circle(screen, "white", [400, 190], 50, 0)  # Head

    pygame.display.flip()
    
pygame.quit()
