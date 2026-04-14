import pygame
import random

def main() :
    pygame.init()
    screen = pygame.display.set_mode((1280, 720))
    clock = pygame.time.Clock()
    running = True
    dt = 0

    player1 = pygame.Vector2(0, 260)
    player2 = pygame.Vector2(1255, 260)
    ball = pygame.Vector2(screen.get_width() / 2, screen.get_height() / 2)
    ball_dir = random.choice(["left", "right"])
    ball_xspeed = 0
    ball_yspeed = 0
    if ball_dir == "right" :
        ball_xspeed = 5
    else :
        ball_xspeed = -5

    while running :
        for event in pygame.event.get() :
            if event.type == pygame.QUIT :
                running = False
        screen.fill("black")

        pygame.draw.rect(screen, "white", (player1[0], player1[1], 25, 200))
        pygame.draw.rect(screen, "white", (player2[0], player2[1], 25, 200))
        pygame.draw.circle(screen, "red", ball, 20)
        
        ball.x += ball_xspeed
#        if ball.x - 20 <= 0 or ball.x + 20 >= 1280 :
#            ball_xspeed = -ball_xspeed
        ball.y += ball_yspeed
        if ball.y - 20 <= 0 or ball.y - 20 >= 720 :
            ball_yspeed = -ball_yspeed

        if ((ball.y >= player1.y - 100 and ball.y <= player1.y + 100) and ball.x - 20 <= 25) :
            ball_xspeed = -ball_xspeed
            ball_yspeed = -ball_yspeed
        if ((ball.y >= player2.y - 100 and ball.y <= player2.y + 100) and ball.x + 20 >= 1255) :
            ball_xspeed = -ball_xspeed
            ball_yspeed = -ball_yspeed

        keys = pygame.key.get_pressed()
        if keys[pygame.K_z] :
            player1.y -= 300 * dt
        if keys[pygame.K_s] :
            player1.y += 300 * dt
        if keys[pygame.K_UP] :
            player2.y -= 300 * dt
        if keys[pygame.K_DOWN] :
            player2.y += 300 * dt

        pygame.display.flip()
        dt = clock.tick(60) / 1000
    pygame.quit()


if __name__ == "__main__" :
    main()