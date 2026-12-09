import pygame
pygame.init()
screen = pygame.display.set_mode((400, 350))
pygame.display.set_caption("MVC Light")
class TrafficLight:
    def __init__(self):
        self.color = "red"
    def change(self):
    #TODO 1: Complete Color changes
        if self.color == "red":
            self.color = "green"

        elif self.color == "green":
            self.color = "yellow"
        else:
            self.color = "red"

def draw_light(screen, light):
    screen.fill("white")
    pygame.draw.rect(screen,"black", (150, 40, 100, 250))

    colors = ["red", "yellow", "green"]

    for i, color in enumerate(colors):
        #TODO 2: Check current color
        if color== light.color:
            display_color = color
        else:
            display_color = "gray"
            pygame.draw.circle(screen, display_color, (200, 90 + i * 75), 25)
            pygame.display.flip()

def main():
    light = TrafficLight()
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
    #TODO 3: Detect keyboard input
        if event.type == pygame.KEYDOWN:
    #TODO 4: Check for Space key
            if event.key == pygame.K_SPACE:
    #TODO 5: Change the model
                light.change()
    #TODO 6: Update the View
            draw_light(screen, light)
    pygame.quit()

main()