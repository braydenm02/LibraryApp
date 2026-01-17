import tkinter as tk

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Library App")
        self.geometry("400x300")
        self.create_widgets()

    def create_widgets(self):
        self.label = tk.Label(self, text="Welcome to the Library App!")
        self.label.pack(pady=20)

    def run(self):
        self.mainloop()
        

if __name__ == "__main__":
    app = App()
    app.run()