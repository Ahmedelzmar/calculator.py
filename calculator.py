import tkinter as tk
from tkinter import ttk


class ProfessionalCalculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Professional Calculator")
        self.root.geometry("420x620")
        self.root.resizable(False, False)
        self.root.configure(bg="#1e1e1e")

        self.expression = ""
        self.display_var = tk.StringVar(value="0")

        self.create_ui()

    def create_ui(self):
        # Display frame
        display_frame = tk.Frame(self.root, bg="#1e1e1e", padx=20, pady=20)
        display_frame.pack(fill="both")

        display = tk.Entry(
            display_frame,
            textvariable=self.display_var,
            font=("Arial", 28),
            justify="right",
            bd=0,
            bg="#2d2d2d",
            fg="white",
            insertbackground="white"
        )
        display.pack(fill="both", ipady=20)

        # Buttons frame
        buttons_frame = tk.Frame(self.root, bg="#1e1e1e", padx=15, pady=15)
        buttons_frame.pack(expand=True, fill="both")

        buttons = [
            ["C", "⌫", "%", "/"],
            ["7", "8", "9", "*"],
            ["4", "5", "6", "-"],
            ["1", "2", "3", "+"],
          ["0", ".", "=", "("],
            [")"]
        ]
    
        # Create grid layout
        row = 0
        for button_row in buttons:
            col = 0
            for text in button_row:
                btn = tk.Button(
                    buttons_frame,
                    text=text,
                    font=("Arial", 18, "bold"),
                    bg="#3a3a3a" if text not in "/*-+=" else "#ff9500",
                    fg="white",
                    activebackground="#555555",
                    activeforeground="white",
                    bd=0,
                    relief="flat",
                    command=lambda t=text: self.on_button_click(t)
                )
                btn.grid(row=row, column=col, sticky="nsew", padx=8, pady=8, ipadx=10, ipady=22)
                col += 1
            row += 1

        # Configure grid weights
        for i in range(6):
            buttons_frame.rowconfigure(i, weight=1)
        for i in range(4):
            buttons_frame.columnconfigure(i, weight=1)

    def on_button_click(self, char):
        if char == "C":
            self.expression = ""
            self.display_var.set("0")
        elif char == "⌫":
            self.expression = self.expression[:-1]
            self.display_var.set(self.expression if self.expression else "0")
        elif char == "=":
            try:
                result = str(eval(self.expression))
                self.display_var.set(result)
                self.expression = result
            except Exception:
                self.display_var.set("Error")
                self.expression = ""
        else:
            self.expression += char
            self.display_var.set(self.expression)


if __name__ == "__main__":
    root = tk.Tk()
    app = ProfessionalCalculator(root)
    root.mainloop()
