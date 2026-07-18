"""A tkinter GUI for the calculator.

Run with:  python calculator_gui.py
Reuses the safe expression evaluator from calculator.py.
"""

import tkinter as tk

from calculator import evaluate, format_result

BG = "#1e1e2e"
DISPLAY_BG = "#11111b"
BTN_BG = "#313244"
BTN_OP_BG = "#45475a"
BTN_EQ_BG = "#89b4fa"
BTN_CLR_BG = "#f38ba8"
FG = "#cdd6f4"
FG_DARK = "#11111b"


class CalculatorApp:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        root.title("Calculator")
        root.configure(bg=BG, padx=12, pady=12)
        root.resizable(False, False)

        self.expression = tk.StringVar(value="")

        self.display = tk.Entry(
            root,
            textvariable=self.expression,
            font=("Consolas", 22),
            bg=DISPLAY_BG,
            fg=FG,
            insertbackground=FG,
            relief="flat",
            justify="right",
            bd=10,
        )
        self.display.grid(row=0, column=0, columnspan=4, sticky="nsew", pady=(0, 10))
        self.display.focus_set()

        buttons = [
            ("C", 1, 0, BTN_CLR_BG, FG_DARK), ("(", 1, 1, BTN_OP_BG, FG), (")", 1, 2, BTN_OP_BG, FG), ("/", 1, 3, BTN_OP_BG, FG),
            ("7", 2, 0, BTN_BG, FG), ("8", 2, 1, BTN_BG, FG), ("9", 2, 2, BTN_BG, FG), ("*", 2, 3, BTN_OP_BG, FG),
            ("4", 3, 0, BTN_BG, FG), ("5", 3, 1, BTN_BG, FG), ("6", 3, 2, BTN_BG, FG), ("-", 3, 3, BTN_OP_BG, FG),
            ("1", 4, 0, BTN_BG, FG), ("2", 4, 1, BTN_BG, FG), ("3", 4, 2, BTN_BG, FG), ("+", 4, 3, BTN_OP_BG, FG),
            ("0", 5, 0, BTN_BG, FG), (".", 5, 1, BTN_BG, FG), ("**", 5, 2, BTN_OP_BG, FG), ("=", 5, 3, BTN_EQ_BG, FG_DARK),
        ]

        for text, row, col, bg, fg in buttons:
            btn = tk.Button(
                root,
                text=text,
                font=("Segoe UI", 14),
                bg=bg,
                fg=fg,
                activebackground=bg,
                activeforeground=fg,
                relief="flat",
                width=5,
                height=2,
                command=lambda t=text: self.on_button(t),
            )
            btn.grid(row=row, column=col, padx=3, pady=3, sticky="nsew")

        root.bind("<Return>", lambda e: self.calculate())
        root.bind("<Escape>", lambda e: self.clear())

    def on_button(self, text: str) -> None:
        if text == "C":
            self.clear()
        elif text == "=":
            self.calculate()
        else:
            self.display.insert(tk.END, text)

    def clear(self) -> None:
        self.expression.set("")

    def calculate(self) -> None:
        expr = self.expression.get().strip()
        if not expr:
            return
        try:
            result = format_result(evaluate(expr))
        except ZeroDivisionError:
            result = "Error: divide by zero"
        except ValueError:
            result = "Error"
        self.expression.set(result)
        self.display.icursor(tk.END)


def main() -> None:
    root = tk.Tk()
    CalculatorApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
