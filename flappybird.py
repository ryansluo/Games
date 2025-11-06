
import pygame
import random

pygame.init()

WIDTH = 640
HEIGHT = 480
SIZE = (WIDTH, HEIGHT)

screen = pygame.display.set_mode(SIZE)
clock = pygame.time.Clock()

# ---------------------------   
# Initialize global variables
pipexsize = 100
pipexloc = 500
pipeysize = random.randrange(50, 350)
pipeysize3=150
pipeysize2=HEIGHT-pipeysize-pipeysize3
pipeyloc = 0  
pipeyloc2 = HEIGHT - pipeysize2  
pipeyloc3 = pipeysize
x = 200
y = 200
xcload=200
ycload=random.randrange(0,400)
xfla=200
yfla=200
gravity=0
gravacc=0.75
jump_strength = -8 
score=0
pipe_passed = False
thicc=80
high=60

# ---------------------------
pic = pygame.image.load("flappy.png")
pic = pygame.transform.scale(pic, (thicc, high))
running = True
pygame.font.init()
font = pygame.font.SysFont('Arial', 30)
Game_over=False
ready=False
while running:
    # EVENT HANDLING
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            gravity = jump_strength
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                gravity = jump_strength
        if event.type == pygame.MOUSEBUTTONDOWN or (event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE):
            if not ready:  
                ready = True



    bird_rect = pygame.Rect(xfla, yfla, thicc-15, high-15)
    pipe_rect_top = pygame.Rect(pipexloc, pipeyloc, pipexsize, pipeysize)
    pipe_rect_bottom = pygame.Rect(pipexloc, pipeyloc2, pipexsize, pipeysize2)
    pipe_rect3 = pygame.Rect(pipexloc, pipeyloc3,40, pipeysize3)
    
    if not Game_over and ready:
        pipexloc-=10
        xcload-=10
        gravity += gravacc
        yfla += gravity

    if bird_rect.colliderect(pipe_rect_top) or bird_rect.colliderect(pipe_rect_bottom):
        Game_over = True

    if yfla >= HEIGHT - 60 or yfla <= 0:
        Game_over=True

    if pipexloc + pipexsize < 0:
            pipexloc = WIDTH
            pipeysize = random.randrange(100,250)
            pipeysize3 = 150
            pipeysize2 = HEIGHT - pipeysize - pipeysize3
            pipeyloc = 0
            pipeyloc2 = HEIGHT - pipeysize2
            pipeyloc3 = pipeysize
            pipe_passed=False
    if xcload<0:
        xcload=WIDTH
    if not Game_over:
        if not pipe_passed and bird_rect.colliderect(pipe_rect3):
            score+=1
            pipe_passed=True

    # GAME STATE UPDATES
    # All game math and comparisons happen here

    # DRAWING
    screen.fill((135, 206, 235))  # always the first drawing command
    pygame.draw.circle(screen, (255,255,255), (xcload, ycload), 30)
    pygame.draw.circle(screen, (255,255,255), (xcload+44, ycload), 30)
    pygame.draw.circle(screen, (255,255,255), (xcload+17, ycload-10), 30)
    pygame.draw.circle(screen, (255,255,255), (xcload-27, ycload-10), 30)

    pygame.draw.rect(screen, (0, 255, 0), pipe_rect_top)
    pygame.draw.rect(screen, (0, 255, 0), pipe_rect_bottom)

    t = font.render(f"Score : {score}", True, (255, 255, 255))
    t_rect = t.get_rect(center=(WIDTH -100 , HEIGHT - 50))
    screen.blit(t, t_rect)

    screen.blit(pic, (xfla,yfla))
    if not ready:
        text = font.render("Press to Start", True, (255, 255, 255))
        text_rect = text.get_rect(center=(WIDTH // 2, HEIGHT // 2))
        screen.blit(text, text_rect)

    if Game_over:
        text = font.render("Game Over", True, (255, 255, 255))
        text_rect = text.get_rect(center=(WIDTH // 2, HEIGHT // 2))
        screen.blit(text, text_rect)
    # Must be the last two lines
    # of the game loop
    pygame.display.flip()
    clock.tick(30)
    #---------------------------


pygame.quit()
