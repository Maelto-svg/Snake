import pygame
import numpy as np

UP = -1
DOWN = 1
LEFT = 2
RIGHT = -2

SNAKE_TICK_SLEEP = 1000

class Snake:
    def __init__(self, x:int, y:int, direction:int, canvas:pygame.Surface):
        self.segments = [(x,y)]
        self.direction = direction
        self.canvas = canvas
        self.previous = [(x,y)]
    
    def draw(self)->None:
        for x, y in self.segments:
            pygame.draw.rect(self.canvas, "green", (64*x+1, 64*y+1, 63,63))

    def add_new_segment(self)->None:
        self.segments.append(self.previous)

    def move(self)->None:
        head = self.segments[0]
        self.previous = self.segments.pop()
        self.segments.insert(0, (head[0]+(self.direction%2-1)*self.direction/2, head[1]+(self.direction%2)*self.direction))
   
    def change_dir(self, new_dir)->None:
        self.direction = new_dir if new_dir + self.direction else self.direction

def reset_canvas(canvas:pygame.Surface)->None:
    canvas.fill("white")
    for i in range(0,8):
        pygame.draw.line(canvas, "black", (i*64, 0), (i*64, 512))
        pygame.draw.line(canvas, "black", (0, i*64), (512, i*64))

def get_free_tiles(snake:Snake)->list[tuple[int, int]]:
    possible = [(i,j) for i in range(8) for j in range(8)]
    real = []
    for p in possible:
        if p not in snake.segments:
            real.append(p)
    return real

def get_new_apple(snake:Snake)->pygame.Rect:
    possible = get_free_tiles(snake)
    n = len(possible)
    chosen = possible[np.random.randint(0,n)]
    return [chosen[0]*64+1, chosen[1]*64+1, 63, 63]

def is_eating(snake:Snake, apple:pygame.Rect):
    return snake.segments[0][0]*64+1 == apple.left and snake.segments[0][1]*64+1==apple.top

def check_losing(snake:Snake)->bool:
    n = len(snake.segments)
    for i in range(n):
        if snake.segments[i][0]<0 or snake.segments[i][1]<0 or snake.segments[i][0]>7 or snake.segments[i][1]>7 :
            return True
        for j in range(i+1,n):
            if snake.segments[i] == snake.segments[j]:
                return True
    return False

def check_winning(snake:Snake)->bool:
    return len(snake.segments) == 64

pygame.init()

canvas = pygame.display.set_mode((512,512))

reset_canvas(canvas)

snake = Snake(0,0,DOWN,canvas)
snake.draw()

apple_init_pos = (np.random.randint(1,8), np.random.randint(1,8))
apple = pygame.draw.rect(canvas, "red",get_new_apple(snake))

pygame.display.flip()

running = True
valid = True

timer = 0

while running:
    reset_canvas(canvas)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    key_pressed = pygame.key.get_pressed()

    if key_pressed[pygame.K_UP]:
        snake.change_dir(UP)
    elif key_pressed[pygame.K_DOWN]:
        snake.change_dir(DOWN)
    elif key_pressed[pygame.K_RIGHT]:
        snake.change_dir(RIGHT)
    elif key_pressed[pygame.K_LEFT]:
        snake.change_dir(LEFT)
    
    if timer >= SNAKE_TICK_SLEEP:
        snake.move()
        if check_losing(snake):
            print("you lost")
            break
        if is_eating(snake, apple):
            snake.add_new_segment()
            if check_winning(snake):
                print("you won")
                break
            apple = get_new_apple(snake)
        timer = 0
    apple = pygame.draw.rect(canvas, "red", apple)
    snake.draw()

    timer += 1
    pygame.display.flip()
