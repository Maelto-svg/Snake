import pygame.draw

class Snake:
    def __init__(self, x:int, y:int, direction:int, canvas:pygame.Surface):
        self.segments = [(x,y)]
        self.direction = direction
        self.canvas = canvas
        self.previous = [(x,y)]
    
    def draw(self)->None:
        for x, y in self.segments[1:]:
            pygame.draw.rect(self.canvas, "green", (64*x+1, 64*y+1, 63,63))
        self.draw_head()
        
    
    def draw_head(self)->None:
        pygame.draw.rect(self.canvas, "green", (64*self.segments[0][0]+1, 64*self.segments[0][1]+1, 63,63))

        if self.direction == -1:
            pygame.draw.rect(self.canvas, "black", (64*self.segments[0][0]+20, 64*self.segments[0][1]+19, 5,2))
            pygame.draw.rect(self.canvas, "black", (64*self.segments[0][0]+39, 64*self.segments[0][1]+19, 5,2))

            pygame.draw.rect(self.canvas, "red", (64*self.segments[0][0]+30, 64*self.segments[0][1]-4, 3,10))
        elif self.direction == 1:
            pygame.draw.rect(self.canvas, "black", (64*self.segments[0][0]+20, 64*self.segments[0][1]+40, 5,2))
            pygame.draw.rect(self.canvas, "black", (64*self.segments[0][0]+39, 64*self.segments[0][1]+40, 5,2))

            pygame.draw.rect(self.canvas, "red", (64*self.segments[0][0]+30, 64*self.segments[0][1]+58, 3,10))
        elif self.direction == -2:
            pygame.draw.rect(self.canvas, "black", (64*self.segments[0][0]+40, 64*self.segments[0][1]+20, 2,5))
            pygame.draw.rect(self.canvas, "black", (64*self.segments[0][0]+40, 64*self.segments[0][1]+39, 2,5))

            pygame.draw.rect(self.canvas, "red", (64*self.segments[0][0]+58, 64*self.segments[0][1]+30, 10,3))
        else:
            pygame.draw.rect(self.canvas, "black", (64*self.segments[0][0]+19, 64*self.segments[0][1]+20, 2,5))
            pygame.draw.rect(self.canvas, "black", (64*self.segments[0][0]+19, 64*self.segments[0][1]+39, 2,5))

            pygame.draw.rect(self.canvas, "red", (64*self.segments[0][0]-4, 64*self.segments[0][1]+30, 10,3))

    def add_new_segment(self)->None:
        self.segments.append(self.previous)

    def move(self)->None:
        head = self.segments[0]
        self.previous = self.segments.pop()
        self.segments.insert(0, (head[0]+(self.direction%2-1)*self.direction/2, head[1]+(self.direction%2)*self.direction))
   
    def change_dir(self, new_dir)->None:
        self.direction = new_dir if new_dir + self.direction else self.direction