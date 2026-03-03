import random

UP:tuple = (0,-1)
DOWN:tuple = (0,1)
LEFT:tuple = (-1,0)
RIGHT:tuple = (1,0)


class Snake():
    def __init__(self,body:list,direction:str):
        self.body = body
        self.direction = direction

    def head(self)->tuple:
        return self.body[-1]
    
    def take_step(self,grow:bool =False):
        hx, hy = self.head()
        x, y = self.direction

        new_head = (hx + x , hy + y)

        self.body.append(new_head)

        if not grow:
            self.body.pop(0)

class Apple():
    def __init__(self,width:int,height:int):
        self.position = (random.randint(0,width-1) , random.randint(0,height-1))
        

class Game():
    def __init__(self,height:int,width:int):
        self.height = height
        self.width = width
        self.score = 0

        self.snake = Snake([(0,0),(1,0)],RIGHT)

        self.apple = Apple(width,height)

    def board_matrix(self)->list:
        matrix = [[None for i in range(self.width)] for j in range(self.height)]

        ax, ay = self.apple.position
        matrix[ay][ax] = "@"

        for x,y in self.snake.body:
            if 0 <= x < self.width and 0 <= y < self.height:
                matrix[y][x] = "0"

        hx, hy = self.snake.head()
        if 0 <= hx < self.width and 0 <= hy < self.height:
            matrix[hy][hx] = "x"

        return matrix

    def render(self)-> None:
        matrix = self.board_matrix()

        print(f"SCORE: {self.score}")

        print("+" + "-" * self.width + "+")

        for row in matrix:
            line =""
            
            for cell in row:
                if cell is None:
                    line += " "
                else:
                    line += cell
            
            print("|" + line + "|")
        
        print("+" + "-" * self.width + "+")

    def play(self):
        while True:
            self.render()
            user_input = input("Enter move(W/A/S/D)").upper()

            if  user_input == "W": self.snake.direction = UP
            elif  user_input == "S": self.snake.direction = DOWN
            elif  user_input == "A": self.snake.direction = LEFT
            elif  user_input == "D": self.snake.direction = RIGHT

            hx,hy = self.snake.head()
            dx,dy = self.snake.direction

            next_position = (hx+dx , hy+dy)

            if next_position == self.apple.position:
                self.snake.take_step(grow=True)
                self.score += 1
                self.apple = Apple(self.width, self.height)
            else:
                self.snake.take_step()

            hx, hy = self.snake.head()

            if hx < 0 or hx >= self.width or hy < 0 or hy >= self.height:
                print(f"Game Over: Out of Bounds! --> FINAL SCORE: {self.score}")
                break

            if (hx,hy) in self.snake.body[:-1]:
                print(f"Game Over: You ate yourself!  --> FINAL SCORE: {self.score}")
                break


game = Game(10,20)
game.play()
