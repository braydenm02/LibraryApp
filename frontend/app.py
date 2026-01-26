import customtkinter as tk

class App(tk.CTk):
    def __init__(self):
        super().__init__()
        landing_page(self).display()

    def create_widgets(self):
        self.label = tk.CTkLabel(self, text="Welcome to the Library App!")
        self.label.pack(pady=20)
    
    def on_click(self):
        self.label.configure(text="Button Clicked!")

    def run(self):
        self.mainloop()
        
class landing_page(tk.CTk):
    def display(self):
        self.title("Library App")
        
        self.geometry("400x300")
        self.create_widgets()
        self.button = tk.CTkButton(self, text="Click Me", command=self.on_click)
        self.button.pack(pady=10)
        return self
    
    def run(self):
        self.mainloop()

        

if __name__ == "__main__":
    app = App()
    app.run()