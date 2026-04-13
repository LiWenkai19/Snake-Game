import tkinter as tk
import random
import time

class SnakeGame(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Snake Game")
        self.geometry("800x800")
        self.resizable(False, False)

        self.width = 800
        self.height = 800
        self.cell_size = 20
        self.snake_direction = 'Right'
        self.snake = [(100, 100), (80, 100), (60, 100)]

        # Added variables for food
        self.small_food_radius=5
        self.large_food_radius=10
        self.food=None
        self.score=0
        self.growth_length=0
        self.start_time=None
        self.total_time=0

        self.menu_frame = tk.Frame(self)
        self.menu_frame.pack(fill="both", expand=True)

        self.game_frame = None
        self.canvas=None
        self.create_menu()

    # Create menu screen
    def create_menu(self):
        for widget in self.menu_frame.winfo_children():
            widget.destroy()
        self.menu_frame.configure(bg='black')
        title_label=tk.Label(self.menu_frame,text="Snake Game",font=("Arial",36),bg='black',fg='white')
        title_label.pack(pady=100)

        start_button=tk.Button(self.menu_frame,text="Start Game",font=("Arial",24),width=20,height=2,command=self.start_game,bg='black',fg='white',activebackground='gray',activeforeground='white')
        start_button.pack(pady=20)

        exit_button=tk.Button(self.menu_frame,text="Exit Game",font=("Arial",24),width=20,height=2,command=self.destroy,bg='black',fg='white',activebackground='gray',activeforeground='white')
        exit_button.pack(pady=10)

    # Start the game
    def start_game(self):
        self.menu_frame.pack_forget()
        if not self.game_frame:
            self.game_frame=tk.Frame(self)
            self.canvas=tk.Canvas(self.game_frame,bg='black',width=self.width,height=self.height)
            self.canvas.pack()
            self.game_frame.pack(fill="both",expand=True)
            self.setup_ui()
            self.create_food()
            self.run_game()
            self.start_time=time.time()

    # Set up the UI
    def setup_ui(self):
        self.bind("<KeyPress>", self.change_direction)

    # Update the UI
    def update_ui(self):
        self.canvas.delete('snake')
        self.canvas.delete('score')
        for x, y in self.snake:
            self.canvas.create_rectangle(x, y, x + self.cell_size, y + self.cell_size, fill='green', tags='snake')
        self.canvas.create_text(70,20,text=f"Length: {self.score}", fill="white", font=("Arial",14), tags='score')

    # Run the game
    def run_game(self):
        self.move_snake()
        self.check_collision_with_food()
        if self.check_collision():
            self.update_ui()
            self.game_over()
            return
        self.update_ui()
        self.after(100, self.run_game)
        if self.score>=8:
            print("Game over! Final snake length: ",self.score)

    # Move snake
    def move_snake(self):
        head_x, head_y = self.snake[0]
        if self.snake_direction == 'Left':
            head_x -= self.cell_size
        elif self.snake_direction == 'Right':
            head_x += self.cell_size
        elif self.snake_direction == 'Up':
            head_y -= self.cell_size
        elif self.snake_direction == 'Down':
            head_y += self.cell_size

        new_head = (head_x, head_y)

        if self.growth_length>0:
            self.snake.insert(0,new_head)
            self.growth_length-=1
        else:
            self.snake=[new_head]+self.snake[:-1]


    # Create food on the screen
    def create_food(self):
        while True:
            x=random.randint(0,(self.width-self.cell_size)//self.cell_size)*self.cell_size
            y=random.randint(0,(self.height-self.cell_size)//self.cell_size)*self.cell_size
            if (x,y) not in self.snake:
                break
        radius=random.choice([self.small_food_radius,self.large_food_radius])

        center_x=x+self.cell_size//2
        center_y=y+self.cell_size//2

        self.food=(center_x,center_y,radius)
        self.canvas.create_oval(center_x-radius,center_y-radius,center_x+radius,center_y+radius,fill='red',tags='food')
        print(f"Food created at ({x},{y}), radius={radius}")


    # Check collision with food and add the score
    def check_collision_with_food(self):
        head_x,head_y=self.snake[0]
        food_x,food_y,food_radius=self.food

        head_center_x=head_x+self.cell_size//2
        head_center_y=head_y+self.cell_size//2

        if abs(head_center_x-food_x)<food_radius and abs(head_center_y-food_y)<food_radius:
            self.canvas.delete('food')
            if food_radius==self.large_food_radius:
                self.score+=2
                self.growth_length+=2
            else:
                self.score+=1
                self.growth_length+=1
            self.create_food()
            self.update_ui()

    # Check collision and game over
    def check_collision(self):
        head_x,head_y=self.snake[0]
        if not(0<=head_x<self.width and 0<=head_y<self.height):
            return True
        if (head_x,head_y) in self.snake[1:]:
            return True
        if self.score>=8 and self.growth_length==0:
            return True
        return False

    # Game over reminder, show the score, and set up restart/exit button
    def game_over(self):
        self.total_time=int(time.time()-self.start_time)
        self.canvas.create_text(
            self.width/2,
            self.height/2-40,
            text=f"Game Over!\nLength: {self.score}\nTime: {self.total_time} s",
            fill="white",
            font=("Arial",24),
            justify="center",
            tags="gameover"
        )

        restart_button=tk.Button(
            self.game_frame,
            text="Restart Game",
            font=("Arial",18),
            width=15,
            bg='black',
            fg='white',
            command=self.restart_game
        )
        self.canvas.create_window(self.width/2,self.height/2+60,window=restart_button,tags="gameover")

        exit_button=tk.Button(
            self.game_frame,
            text="Exit Game",
            font=("Arial",18),
            width=15,
            bg='black',
            fg='white',
            command=self.exit_game
        )
        self.canvas.create_window(self.width/2,self.height/2+110,window=exit_button,tags="gameover")

    # Restart the game
    def restart_game(self):
        self.canvas.delete("all")
        self.game_frame.pack_forget()
        self.game_frame=None
        self.canvas=None
        self.snake=[(100,100),(80,100),(60,100)]
        self.score=0
        self.growth_length=0
        self.snake_direction='Right'
        self.game_frame=tk.Frame(self)
        self.canvas=tk.Canvas(self.game_frame,bg='black',width=self.width,height=self.height)
        self.canvas.pack()
        self.game_frame.pack(fill="both",expand=True)
        self.setup_ui()
        self.create_food()
        self.run_game()
        self.start_time=time.time()

    # Exit the game
    def exit_game(self):
        self.destroy()

    # Change the direction of the snake through the keyboard
    def change_direction(self, event):
        opposite_directions = {'Left': 'Right', 'Right': 'Left', 'Up': 'Down', 'Down': 'Up'}
        if event.keysym in ['Left', 'Right', 'Up', 'Down']:
            # Check if the new direction is opposite to the current direction
            if event.keysym != opposite_directions[self.snake_direction]:
                self.snake_direction = event.keysym


if __name__ == "__main__":
    game = SnakeGame()
    game.mainloop()
