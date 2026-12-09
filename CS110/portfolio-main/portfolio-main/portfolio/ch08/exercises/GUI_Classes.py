import pygame
import pygame_menu

class Game:
    def __init__(self):
        pygame.init()
        self.width = 600
        self.height = 400
        self.screen = pygame.display.set_mode((self.width, self.height))
        self.clock = pygame.time.Clock()  # Controls frame rate
        self.State = "START"

        # 1. Ball properties (position, size, and speed)
        self.ball_x = self.width // 2
        self.ball_y = self.height // 2
        self.ball_radius = 15
        self.ball_speed_x = 4
        self.ball_speed_y = 4

    def mainloop(self):
        while True:
            if self.State == "START":
                self.startloop()
            elif self.State == "GAME":
                self.gameloop()
            elif self.State == "QUIT":
                break
        pygame.quit()

    def start_game(self):
        self.State = "GAME"

    def startloop(self):
        self.menu = pygame_menu.Menu("Start Screen", self.width - 20, self.height / 2)
        self.menu.add.label("Click Start to begin", font_size=14)
        self.menu.add.button("Start", self.start_game)

        while self.State == "START":
            events = pygame.event.get()
            for event in events:
                if event.type == pygame.QUIT:
                    self.State = "QUIT"
                    return

            self.screen.fill((0, 0, 0))
            if self.menu.is_enabled():
                self.menu.update(events)
                self.menu.draw(self.screen)

            pygame.display.flip()
            self.clock.tick(60)

    def gameloop(self):
        while self.State == "GAME":
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.State = "QUIT"
                    return


            # 2. Move the ball
            self.ball_x += self.ball_speed_x
            self.ball_y += self.ball_speed_y

            # 3. Bounce off the edges of the screen
            if self.ball_x - self.ball_radius <= 0 or self.ball_x + self.ball_radius >= self.width:
                self.ball_speed_x *= -1
            if self.ball_y - self.ball_radius <= 0 or self.ball_y + self.ball_radius >= self.height:
                self.ball_speed_y *= -1

            # 4. Clear screen and draw the ball
            self.screen.fill((30, 30, 30))  # Dark gray background
            pygame.draw.circle(
                self.screen, 
                (255, 100, 100),  # Red-ish color (RGB)
                (int(self.ball_x), int(self.ball_y)), 
                self.ball_radius
            )

            pygame.display.flip()
            self.clock.tick(60)  # Locks game to 60 FPS so the ball doesn't fly too fast

if __name__ == "__main__":
    game = Game()
    game.mainloop()

{}
git pull
git add 
git push