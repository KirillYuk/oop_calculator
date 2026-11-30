import tkinter as tk

from app.calculator import Calculator


class CalculatorWindow:
    def __init__(self):
        self.calculator = Calculator()

        self.window = tk.Tk()
        self.window.title('Calculator')
        self.window.resizable(False, False)

        self.display_value = tk.StringVar()

        self.create_display()
        self.create_buttons()

    def create_display(self):
        display = tk.Entry(
            self.window,
            textvariable=self.display_value,
            justify='right',
            font=('Arial', 20),
            width=15,
            state='readonly',
        )

        display.grid(row=0, column=0, columnspan=4, padx=10, pady=10)

    def create_buttons(self):
        buttons = [
            ('7', 1, 0),
            ('8', 1, 1),
            ('9', 1, 2),
            ('4', 2, 0),
            ('5', 2, 1),
            ('6', 2, 2),
            ('1', 3, 0),
            ('2', 3, 1),
            ('3', 3, 2),
            ('0', 4, 0),
            ('.', 4, 1),
            ('C', 4, 2),
            ('<Back', 4, 3),
        ]

        for text, row, column in buttons:
            if text.isdigit():
                command = lambda digit=text: self.handle_digit(digit)
            elif text == '.':
                command = self.handle_decimal_point
            elif text == 'C':
                command = self.handle_clear
            else:
                command = self.handle_backspace

            button = tk.Button(
                self.window, text=text, width=5, height=2, command=command
            )

            button.grid(row=row, column=column, padx=3, pady=3)

    def handle_digit(self, digit):
        try:
            self.calculator.input_digit(digit)
            self.update_display()
        except ValueError as error:
            self.show_error(error)

    def handle_decimal_point(self):
        try:
            self.calculator.input_decimal_point()
            self.update_display()
        except ValueError as error:
            self.show_error(error)

    def handle_clear(self):
        self.calculator.clear()
        self.update_display()

    def handle_backspace(self):
        self.calculator.delete_last_symbol()
        self.update_display()

    def update_display(self):
        value = self.calculator.get_display_value()
        self.display_value.set(value)

    def show_error(self, error):
        self.display_value.set(str(error))

    def run(self):
        self.window.mainloop()


if __name__ == '__main__':
    application = CalculatorWindow()
    application.run()
