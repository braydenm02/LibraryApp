# this file will be used to write a landing page for app.py to display
#  upon opening the application

# app.py will handle listening for user interaction on this page and main loop

import customtkinter as tk
class LandingPage(tk.CTkFrame):
    def __init__(self, master):
        super().__init__(master)
        self.pack(fill="both", expand=True)
        self.create_widgets()

    def create_widgets(self):
        self.label = tk.CTkLabel(self, text="Welcome to the Library App!")
        self.label.pack(pady=20)

        self.start_button = tk.CTkButton(self, text="Get Started", command=self.on_start)
        self.start_button.pack(pady=10)

    def on_start(self):
        self.label.configure(text="Let's get started!")
        self.start_button.configure(state="disabled")
