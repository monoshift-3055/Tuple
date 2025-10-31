import random, pygame, time

pygame.init()
screen_size = (800, 600)
screen = pygame.display.set_mode(screen_size)
pygame.display.set_caption("square")

square_position =[400, 300]
square = pygame.Surface(screen_size)
square_size = (50, 50)
square_color = (200, 0, 0)
start_time = time.time()
duration = 1
running = True
while True:
 while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_w:
                square_position[1] -= 10
            if event.key == pygame.K_s:
                square_position[1] += 10
            if event.key == pygame.K_a:
                square_position[0] -= 10
            if event.key == pygame.K_d:
                square_position[0] += 10

    current_time = time.time()
    if current_time - start_time >= duration:
       start_time = current_time
       red_primary = random.randint(0, 255)
       green_primary = random.randint(0, 255)
       blue_primary = random.randint(0, 255)
       square_color = (green_primary, green_primary, blue_primary)

       # square_position[2] = random.randint(10, 100)
       # square_position[3] = random.randint[2]


    pygame.draw.rect( screen, square_color, (square_position[0], square_position[1], square_size[0], square_size[1]))
    pygame.display.update()