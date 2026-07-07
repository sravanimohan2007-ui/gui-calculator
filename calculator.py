import tkinter as tk

class CalculatorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Calculator")
        self.root.geometry("350x450")
        self.root.configure(bg="#1E293B")
        self.root.resizable(False, False)

        # Stores the current mathematical expression
        self.expression = ""

        # Display Screen
        self.display_label = tk.Label(
            root,
            text="0",
            font=("Courier", 28, "bold"),
            anchor="e",
            bg="#0F172A",
            fg="#38BDF8",
            padx=15,
            pady=20
        )
        self.display_label.pack(fill="x", padx=15, pady=15)

        # Buttons Frame
        self.grid_frame = tk.Frame(root, bg="#1E293B")
        self.grid_frame.pack(fill="both", expand=True, padx=15, pady=(0, 15))

        # Button Layout
        button_layout = [
            ['C', '(', ')', '/'],
            ['7', '8', '9', '*'],
            ['4', '5', '6', '-'],
            ['1', '2', '3', '+'],
            ['0', '.', '=', '']
        ]

        # Grid Configuration
        for i in range(5):
            self.grid_frame.rowconfigure(i, weight=1)
        for j in range(4):
            self.grid_frame.columnconfigure(j, weight=1)

        # Create Buttons
        for row_idx, row in enumerate(button_layout):
            for col_idx, text in enumerate(row):
                if text == '':
                    continue

                if text in ['/', '*', '-', '+', '=']:
                    btn_bg, btn_fg = "#F97316", "white"
                elif text == 'C':
                    btn_bg, btn_fg = "#EF4444", "white"
                else:
                    btn_bg, btn_fg = "#334155", "white"

                column_span = 2 if text == '=' else 1

                btn = tk.Button(
                    self.grid_frame,
                    text=text,
                    font=("Helvetica", 14, "bold"),
                    bg=btn_bg,
                    fg=btn_fg,
                    activebackground="#475569",
                    activeforeground="white",
                    borderwidth=0,
                    cursor="hand2",
                    command=lambda t=text: self.on_button_click(t)
                )

                btn.grid(
                    row=row_idx,
                    column=col_idx,
                    columnspan=column_span,
                    sticky="nsew",
                    padx=4,
                    pady=4
                )

    def on_button_click(self, char):
        if char == 'C':
            self.expression = ""
            self.display_label.config(text="0")

        elif char == '=':
            try:
                result = str(eval(self.expression))
                self.display_label.config(text=result)
                self.expression = result
            except Exception:
                self.display_label.config(text="Error")
                self.expression = ""

        else:
            self.expression += str(char)
            self.display_label.config(text=self.expression)


if __name__ == "__main__":
    root = tk.Tk()
    app = CalculatorApp(root)
    root.mainloop()