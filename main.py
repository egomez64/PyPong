import pygame
import random

class player(object) :
    def __init__(self, x, y, width, height):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
    vel = 5

class ball(object) :
    def __init__(self, x, y, radius, velx, vely) :
        self.x = x
        self.y = y
        self.radius = radius
        self.velx = velx
        self.vely = vely


def main() :
    pygame.init()
    screen = pygame.display.set_mode((1280, 720))
    #clock = pygame.time.Clock()
    running = True
    # dt = 0

    player1 = player(0, 260, 25, 200)
    player2 = player(1255, 260, 25, 200)
    ball1 = ball(screen.get_width() / 2, screen.get_height() / 2, 20)
    ball_dir = random.choice(["left", "right"])
    ball.vely = 0
    if ball_dir == "right" :
        # ball_xspeed = 5
        ball1.velx = 5
    else :
        ball1.velx = -5

    while running :
        for event in pygame.event.get() :
            if event.type == pygame.QUIT :
                running = False

        ball1.x += ball1.velx
        if ball1.x - ball1.radius <= 0 or ball1.x + ball1.radius >= 1280 :
            ball1.x = -ball1.x
        ball1.y += ball1.vely
        if ball1.y - ball1.radius <= 0 or ball1.y - ball1.radius >= 720 :
            ball1.vely = -ball1.vely

        if ((ball1.y >= player1.y - player1.height / 2 and ball1.y <= player1.y + player1.height / 2) 
            and ball1.x - ball1.radius <= screen.get_width() + player1.width) :
            ball1.vel = -ball1.vel
        if ((ball1.y >= player2.y - player2.height / 2 and ball1.y <= player2.y + player2.height / 2) 
            and ball1.x + ball1.radius >= screen.get_width() - player1.width) :
            ball1.velx = -ball1.velx
            ball.vely = -ball1.vely

        keys = pygame.key.get_pressed()
        if keys[pygame.K_z] :
            player1.y -= player1.vel
        if keys[pygame.K_s] :
            player1.y += player1.vel
        if keys[pygame.K_UP] :
            player2.y -= player2.vel
        if keys[pygame.K_DOWN] :
            player2.y += player2.vel

        screen.fill("black")
        pygame.draw.rect(screen, "white", (player1))
        pygame.draw.rect(screen, "white", (player2))
        pygame.draw.circle(screen, "red", ball1, 20)

        pygame.display.update()
    pygame.quit()


if __name__ == "__main__" :
    main()