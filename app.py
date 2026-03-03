import random #Importing random library for the Apple 

#All the directions the snake going to move 
UP:tuple = (0,-1)
DOWN:tuple = (0,1)
LEFT:tuple = (-1,0)
RIGHT:tuple = (1,0)

#Snake class
class Snake():
    def __init__(self,body:list,direction:tuple):
        self.body = body #Body of the snake(Intializing)
        self.direction = direction #Assigning the direction of the snake(Intializing)

    def head(self)->tuple: #Head function which returns the head of the snake
        return self.body[-1]
    
    def take_step(self,width:int,height:int,grow:bool =False): #Take Step Funtion implement the snake's directiona and it's growth 
        hx, hy = self.head() #Head's matrix placement assigned to hx and hy
        x, y = self.direction #Snake's Direction assigned to x and y

        new_head = ((hx + x) % width , (hy + y) % height) #Snake's head new location

        self.body.append(new_head)

        if not grow:
            self.body.pop(0) #Removing the Snake's old head

#Apple class
class Apple():
    def __init__(self,width:int,height:int):
        self.position = (random.randint(0,width-1) , random.randint(0,height-1)) #Apple's position in the matrix(Intializing)
        
#Game Class
class Game():
    def __init__(self,height:int,width:int):
        self.height = height #Grid Matrix Height(Intializing)
        self.width = width #Grid Matrix Width(Initializing)
        self.score = 0 #Score card(Intializing)

        self.snake = Snake([(0,0),(1,0)],RIGHT) #Creating a Snake Class Object in the Game Class

        self.apple = Apple(width,height) #Creating a Apple class Object in the Game class

    def board_matrix(self)->list: #Board matrix create and return the matrix field for the game
        matrix = [[None for i in range(self.width)] for j in range(self.height)] #Creating a matrix ground as a None

        ax, ay = self.apple.position #Apple's position assigned to ax and ay
        matrix[ay][ax] = "@" #Apple's location in the matrix as @

        for x,y in self.snake.body: #For loop to create the body of the snake 
            #if 0 <= x < self.width and 0 <= y < self.height: 
            matrix[y][x] = "0" #Assigning the body of the snake as O

        hx, hy = self.snake.head() #Snake head's location is assigned to the hx and hy
        #if 0 <= hx < self.width and 0 <= hy < self.height:
        matrix[hy][hx] = "x" #Assigning the head of the snake as X

        return matrix #returning the matrix

    def render(self)-> None: #render function create's the border and the base of the matrix
        matrix = self.board_matrix() #Call's the board matrix function and assigns it to the matrix 

        print(f"SCORE: {self.score}") #Score board

        print("+" + "-" * self.width + "+") #Top of the matrix(Border)

        for row in matrix: # For loop to set the final base and left-right border for the game
            line =""
            
            for cell in row:
                if cell is None: #Replace the None with " "
                    line += " "
                else:
                    line += cell #ensure the cell content is string
            
            print("|" + line + "|") #Right and Left of the matrix(Border)
        
        print("+" + "-" * self.width + "+") #Bottom of the matrix(Border)

    def play(self): #Play function to start the game
        while True: #starting the game by while loop(Making sure the game doesn't end until the player is either player is out of the border or bite himself) 
            self.render()
            user_input = input("Enter move(W/A/S/D)").upper() #Input for the direction

            if  user_input == "W": self.snake.direction = UP #If "W" snake moves UP
            elif  user_input == "S": self.snake.direction = DOWN #If "W" snake moves UP
            elif  user_input == "A": self.snake.direction = LEFT #If "W" snake moves UP
            elif  user_input == "D": self.snake.direction = RIGHT #If "W" snake moves UP

            hx,hy = self.snake.head() #Call head function and assign the loction to hx and hy
            dx,dy = self.snake.direction #Assigning the new diection of the snake to dx and dy

            next_position = ((hx+dx) % self.width , (hy+dy) % self.height) #New position of the snake 

            if next_position == self.apple.position: #Check if the Snake captured the apple
                self.snake.take_step(self.width,self.height,grow=True) #If yes, call take step function and also update the grow of take step to TRUE
                self.score += 1 #Score Increment
                self.apple = Apple(self.width, self.height) #Apple's new location created
            else:
                self.snake.take_step(self.width,self.height) #If no, Call take step funtion without updating the grow

            hx, hy = self.snake.head()

            '''if hx < 0 or hx >= self.width or hy < 0 or hy >= self.height: #check the snake went outside
                print(f"Game Over: Out of Bounds! --> FINAL SCORE: {self.score}") #If yes, give score and call of the game
                break #Close the game by breaking the game'''

            if (hx,hy) in self.snake.body[:-1]: #Check whether snake bite it's own body
                print(f"Game Over: You ate yourself!  --> FINAL SCORE: {self.score}") #If yes, give score and call of the game
                break #Close the game by breaking the game


game = Game(20,30)
game.play()