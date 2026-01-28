#67011615 #La Min Maung
from tkinter import *
from tkinter import messagebox, Toplevel, Entry
import random
import time

class BaseBalloon:
    def __init__(self, canvas, x, y):
        self.canvas = canvas
        self.x = x
        self.y = y
        self.balloon = None
        self.string = None
        
    def move(self):
        
        pass
        
    def remove(self):
        self.canvas.delete(self.balloon)
        self.canvas.delete(self.string)

class MenuBalloon(BaseBalloon):
    def __init__(self, canvas):
        size = random.randint(30, 50)
        x = random.randint(0, 700)
        super().__init__(canvas, x, 650)
        
        colors = ["#FF6B6B", "#4ECDC4", "#45B7D1", "#96CEB4", "#FFEEAD", "#D4A5A5"]
        color = random.choice(colors)
        
        self.balloon = canvas.create_oval(
            self.x, self.y,
            self.x + size, self.y + size,
            fill=color,
            outline=color
        )
        
        string_length = random.randint(15, 25)
        self.string = canvas.create_line(
            self.x + size//2, self.y + size,
            self.x + size//2 - 5, self.y + size + string_length//2,
            self.x + size//2 + 5, self.y + size + string_length,
            smooth=True,
            fill="white",
            width=1.5
        )
        
        self.speed = random.uniform(0.5, 1.5)
        self.x_speed = random.uniform(-0.2, 0.2)
        
    def move(self):
        self.y -= self.speed
        self.x += self.x_speed
        self.canvas.move(self.balloon, self.x_speed, -self.speed)
        self.canvas.move(self.string, self.x_speed, -self.speed)
        return self.y < -100

class GameBalloon(BaseBalloon):
    def __init__(self, canvas, x, y, color="blue", size=(40, 60), speed=2):
        super().__init__(canvas, x, y)
        self.width, self.height = size
        self.speed = speed
        
        self.balloon = canvas.create_oval(
            x - self.width//2,
            y - self.height//2,
            x + self.width//2,
            y + self.height//2,
            fill=color,
            outline="darkblue",
            width=2
        )
        
        string_start_x = x
        string_start_y = y + self.height//2
        string_end_y = string_start_y + 20
        
        self.string = canvas.create_line(
            string_start_x,
            string_start_y,
            string_start_x - 5,
            string_start_y + 10,
            string_start_x + 5,
            string_end_y,
            smooth=True,
            fill="black",
            width=1.5
        )
        
    def move(self):
        self.y -= self.speed
        self.canvas.move(self.balloon, 0, -self.speed)
        self.canvas.move(self.string, 0, -self.speed)
        return self.y < -self.height
        
    def pop(self):
        self.canvas.delete(self.balloon)
        self.canvas.delete(self.string)

class BaseGame:
    def __init__(self):
        self.root = Tk()
        self.root.title("Balloon Pop Game")
        
        self.canvas = Canvas(self.root, width=400, height=600, bg="lightblue")
        self.canvas.pack(pady=20)
        
        self.info_frame = Frame(self.root)
        self.info_frame.pack(fill='x', padx=20)
        
        self.score_label = Label(self.info_frame, text="Score: 0")
        self.score_label.pack(side='left', padx=10)
        
        self.strikes_label = Label(self.info_frame, text="Strikes: 0")
        self.strikes_label.pack(side='left', padx=10)
        
        self.initialize_game_state()
        self.canvas.bind("<Button-1>", self.on_click)
        
    def initialize_game_state(self):
        self.balloons = []
        self.score = 0
        self.strikes = 0
        self.game_active = True
        self.spawn_rate = 0.02
        
        self.score_label.config(text="Score: 0")
        self.strikes_label.config(text="Strikes: 0")
        
    def update_difficulty(self):
        
        pass
        
    def spawn_balloon(self):
        
        pass
        
    def add_strike(self):
        self.strikes += 1
        self.strikes_label.config(text=f"Strikes: {self.strikes}")
        
        if self.strikes >= 3:
            self.game_over()
            
    def game_over(self):
        
        pass
        
    def update(self):
        
        pass
        
    def on_click(self, event):
        
        pass
        
    def run(self):
        self.root.mainloop()
class NormalGame(BaseGame):
    def __init__(self):
        super().__init__()
        self.mode_label = Label(self.info_frame, text="Normal Mode")
        self.mode_label.pack(side='right', padx=10)
        
        def return_to_menu():
            self.root.destroy()
            menu = GameMenu()
            menu.run()
    
        menu_button = Button(self.info_frame, text="Return to Menu", command=return_to_menu)
        menu_button.pack(side='right', padx=10)
        
        self.update()  # Start the game loop
        
    def spawn_balloon(self):
        x = random.randint(50, 350)
        color = random.choice(["red", "blue", "green", "purple", "orange"])
        balloon = GameBalloon(self.canvas, x, 600, color)
        self.balloons.append(balloon)
    
    def update_difficulty(self):
        
        pass
    
    def update(self):
        if self.game_active:
            self.update_difficulty()
            
            for balloon in self.balloons[:]:
                if balloon.move():
                    balloon.pop()
                    self.balloons.remove(balloon)
                    self.add_strike()
            
            if random.random() < self.spawn_rate:
                self.spawn_balloon()
                
        self.root.after(16, self.update)
        
    def on_click(self, event):
        if not self.game_active:
            return
            
        hit = False
        for balloon in self.balloons[:]:
            bbox = self.canvas.bbox(balloon.balloon)
            if bbox:
                if (bbox[0] <= event.x <= bbox[2] and 
                    bbox[1] <= event.y <= bbox[3]):
                    balloon.pop()
                    self.balloons.remove(balloon)
                    self.score += 1
                    self.score_label.config(text=f"Score: {self.score}")
                    hit = True
                    break
        
        if not hit:
            self.add_strike()
            
    def game_over(self):
        self.game_active = False
        
        for balloon in self.balloons:
            balloon.pop()
        self.balloons.clear()
        
        self.game_over_text = self.canvas.create_text(
            200, 300,
            text=f"Game Over!\nFinal Score: {self.score}",
            font=("Arial", 24),
            fill="red",
            justify="center"
        )
        
        button_frame = Frame(self.root)
        button_frame.pack(pady=10)
        
        self.retry_button = Button(button_frame, text="Play Again", 
                                 command=self.reset_game)
        self.retry_button.pack(pady=10)
        
    def reset_game(self):
        self.canvas.delete("all")
        for widget in self.root.winfo_children():
            if isinstance(widget, Frame) and widget != self.info_frame:
                widget.destroy()
        self.initialize_game_state()

class DifficultGame(BaseGame):
    def __init__(self):
        super().__init__()
        self.start_time = time.time()
        self.initial_speed = 2
        self.current_speed = self.initial_speed
        self.difficulty_level = 0
        
        self.difficulty_label = Label(self.info_frame, text="Entry Mode")
        self.difficulty_label.pack(side='right', padx=10)

        def return_to_menu():
            self.root.destroy()
            menu = GameMenu()
            menu.run()
    
        menu_button = Button(self.info_frame, text="Return to Menu", command=return_to_menu)
        menu_button.pack(side='right', padx=10)
        
        self.update()  # Start the game loop
        
    def spawn_balloon(self):
        x = random.randint(50, 350)
        color = random.choice(["red", "blue", "green", "purple", "orange"])
        balloon = GameBalloon(self.canvas, x, 600, color, speed=self.current_speed)
        balloon.speed = self.current_speed
        self.balloons.append(balloon)

    def update_difficulty(self):
        current_time = time.time() - self.start_time
    
        if current_time >= 20:
            self.current_speed = 4
            self.spawn_rate = 0.04
            self.difficulty_label.config(text="Hard Mode")
            for balloon in self.balloons:
                balloon.speed = self.current_speed
        
        elif current_time >= 10:
            self.current_speed = 3
            self.spawn_rate = 0.03
            self.difficulty_label.config(text="Medium Mode")
            for balloon in self.balloons:
                balloon.speed = self.current_speed
                
    def save_score(self):
        name_window = Toplevel(self.root)
        name_window.title("Save Score")
        name_window.geometry("300x150")
        
        Label(name_window, text="Enter your name:").pack(pady=10)
        name_entry = Entry(name_window)
        name_entry.pack(pady=5)
        
        def check_and_save():
            player_name = name_entry.get().strip()
            
            # Empty name or only spaces (error handling)
            if not player_name:
                messagebox.showwarning("Invalid Name", "Please enter a name!")
                return
                
            # Name Length (error handling)
            if len(player_name) < 2 or len(player_name) > 20:
                messagebox.showwarning("Invalid Name", "Name must be between 2 and 20 characters!")
                return
                
            # Check for special characters (only allow letters, numbers, and spaces)
            if not all(c.isalnum() or c.isspace() for c in player_name):
                messagebox.showwarning("Invalid Name", 
                    "Name can only contain letters, numbers, and spaces!")
                return
                
            # Check if name exists
            existing_name = False
            try:
                with open("high_scores.txt", "r") as file:
                    lines = file.readlines()
                    for line in lines:
                        saved_name = line.strip().split(",")[0].strip()
                        if saved_name.lower() == player_name.lower():  # Case Check
                            existing_name = True
                            break
                        
                if existing_name:
                    response = messagebox.askyesno("Name Exists", 
                        f"A player with name '{player_name}' already exists.\n"
                        f"Add the score to that {player_name}?")
                    
                    if response:  # If yes, save with the same name
                        with open("high_scores.txt", "a") as file:
                            file.write(f"{player_name},{self.score}\n")
                        name_window.destroy()
                        messagebox.showinfo("Success", "Score saved successfully!")
                    # If no, give option to change name
                        
                else:  # New name
                    with open("high_scores.txt", "a") as file:
                        file.write(f"{player_name},{self.score}\n")
                    name_window.destroy()
                    messagebox.showinfo("Success", "Score saved successfully!")
                        
            except FileNotFoundError:  # First time saving any score
                with open("high_scores.txt", "w") as file:
                    file.write(f"{player_name},{self.score}\n")
                name_window.destroy()
                messagebox.showinfo("Success", "Score saved successfully!")
                
        Button(name_window, text="Save", command=check_and_save).pack(pady=10)
                
    def game_over(self):
        self.game_active = False
        
        for balloon in self.balloons:
            balloon.pop()
        self.balloons.clear()
        
        self.game_over_text = self.canvas.create_text(
            200, 300,
            text=f"Game Over!\nFinal Score: {self.score}",
            font=("Arial", 24),
            fill="red",
            justify="center"
        )
        
        button_frame = Frame(self.root)
        button_frame.pack(pady=10)
        
        self.retry_button = Button(button_frame, text="Play Again", 
                                 command=self.reset_game)
        self.retry_button.pack(side='left', padx=5)
        
        self.save_button = Button(button_frame, text="Save Score", 
                                command=self.save_score)
        self.save_button.pack(side='left', padx=5)
                
    def reset_game(self):
        self.canvas.delete("all")
        for widget in self.root.winfo_children():
            if isinstance(widget, Frame) and widget != self.info_frame:
                widget.destroy()
        self.initialize_game_state()
        self.start_time = time.time()  # Reset the time for difficulty scaling
        
    def update(self):
        if self.game_active:
            self.update_difficulty()
            
            for balloon in self.balloons[:]:
                if balloon.move():
                    balloon.pop()
                    self.balloons.remove(balloon)
                    self.add_strike()
            
            if random.random() < self.spawn_rate:
                self.spawn_balloon()
                
        self.root.after(16, self.update)
    
    def on_click(self, event):
        if not self.game_active:
            return
            
        hit = False
        for balloon in self.balloons[:]:
            bbox = self.canvas.bbox(balloon.balloon)
            if bbox:
                if (bbox[0] <= event.x <= bbox[2] and 
                    bbox[1] <= event.y <= bbox[3]):
                    balloon.pop()
                    self.balloons.remove(balloon)
                    self.score += 1
                    self.score_label.config(text=f"Score: {self.score}")
                    hit = True
                    break
        
        if not hit:
            self.add_strike()

class GameMenu:
    def __init__(self):
        self.window = Tk()
        self.window.geometry("700x600")
        self.window.title("Game")
        self.window.config(bg="#276AB7")
        
        self.canvas = Canvas(self.window, width=700, height=600, 
                           bg="#276AB7", highlightthickness=0)
        self.canvas.place(x=0, y=0)
        
        button1 = Button(self.window, text="Start game", bg='white', 
                        padx=20, pady=20, command=self.start_game)
        button2 = Button(self.window, text="Difficult mode", bg='white', 
                        padx=20, pady=20, command=self.start_difficult_game)
        button3 = Button(self.window, text="Score board", bg='white', 
                        padx=20, pady=20, command=self.show_scoreboard)
        button4 = Button(self.window, text="Exit", bg='white', padx=20, pady=20,
                        command=self.window.destroy)
        
        for button in (button1, button2, button3, button4):
            button.config(font=("Helvetica", 30))
            button.pack(pady=30)
            
        self.balloons = []
        self.animate_balloons()

    def show_scoreboard(self):
        score_window = Toplevel(self.window)
        score_window.title("High Scores")
        score_window.geometry("400x500")
        
        Label(score_window, text="High Scores (Difficult Mode)", 
              font=("Helvetica", 20)).pack(pady=20)
        
        try:
            with open("high_scores.txt", "r") as file:
                scores = []
                for line in file:
                    name, score = line.strip().split(",")
                    scores.append((name, int(score)))
                
                # Sort scores in descending order
                scores.sort(key=lambda x: x[1], reverse=True)
                
                # Display top 10 scores
                for i, (name, score) in enumerate(scores[:10], 1):
                    score_text = f"{i}. {name}: {score}"
                    Label(score_window, text=score_text, 
                          font=("Helvetica", 14)).pack(pady=5)
                          
        except FileNotFoundError:
            Label(score_window, text="No scores yet!", 
                  font=("Helvetica", 14)).pack(pady=20)
        
    def start_game(self):
        self.window.destroy()
        game = NormalGame()  
        game.run()

    def start_difficult_game(self):
        self.window.destroy()
        game = DifficultGame()
        game.run()
        
    def animate_balloons(self):
        for balloon in self.balloons[:]:
            if balloon.move():
                balloon.remove()
                self.balloons.remove(balloon)
                
        if random.random() < 0.03 and len(self.balloons) < 10:
            self.balloons.append(MenuBalloon(self.canvas))
            
        self.window.after(16, self.animate_balloons)
        
    def run(self):
        self.window.mainloop()

if __name__ == "__main__":
    menu = GameMenu()
    menu.run()
