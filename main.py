import pygame
import random

class player(object) :
    def __init__(self, x, y, width, height, vel):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.vel = vel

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
    running = True

    player1 = player(0, 260, 25, 200, 0.5)
    player2 = player(1255, 260, 25, 200, 0.5)
    ball1 = ball(screen.get_width() / 2, screen.get_height() / 2, 20, 5, 0)
    ball_dir = random.choice(["left", "right"])
    if ball_dir == "right" :
        ball1.velx = 0.3
    else :
        ball1.velx = -0.3

    while running :
        for event in pygame.event.get() :
            if event.type == pygame.QUIT :
                running = False

        ball1.x += ball1.velx
        if ball1.x - ball1.radius <= 0 or ball1.x + ball1.radius >= 1280 :
            ball1.velx = -ball1.velx
        ball1.y += ball1.vely
        if ball1.y - ball1.radius <= 0 or ball1.y + ball1.radius >= 720 :
            ball1.vely = -ball1.vely

        if ((ball1.y + ball1.radius >= player1.y and ball1.y - ball1.radius  <= player1.y + player1.height) 
            and ball1.x - ball1.radius <= player1.x + player1.width) :
            ball1.x = player1.x + player1.width + ball1.radius
            ball1.velx = -ball1.velx
        if ((ball1.y + ball1.radius >= player2.y and ball1.y - ball1.radius <= player2.y + player2.height) 
            and ball1.x + ball1.radius >= player2.x) :
            ball1.x = player2.x - ball1.radius
            ball1.velx = -ball1.velx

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
        pygame.draw.rect(screen, "white", (player1.x, player1.y, player1.width, player1.height))
        pygame.draw.rect(screen, "white", (player2.x, player2.y, player2.width, player2.height))
        pygame.draw.circle(screen, "red", (ball1.x, ball1.y), ball1.radius)

        pygame.display.update()
    pygame.quit()


if __name__ == "__main__" :
    main()