import tkinter as tk

from app.calculator import Calculator
from app.number_system import NumberSystemConverter


class CalculatorWindow:
    def __init__(self):
        self.calculator = Calculator()

        self.window = tk.Tk()
        self.window.title('Calculator')
        self.window.resizable(False, False)

        self.expression_value = tk.StringVar()
        self.display_value = tk.StringVar()

        self.result_show = False

        self.hex_buttons = []
        self.numeric_buttons = {}
        self.decimal_point_button = None

        self.create_number_system_buttons()
        self.create_display()
        self.create_buttons()
        self.create_hex_buttons()
        self.update_input_buttons()

    def create_number_system_buttons(self):
        modes = [
            ('DEC', NumberSystemConverter.DECIMAL),
            ('BIN', NumberSystemConverter.BINARY),
            ('HEX', NumberSystemConverter.HEXADECIMAL),
        ]

        for column, (name, base) in enumerate(modes):
            button = tk.Button(
                self.window,
                text=name,
                width=5,
                command=lambda selected_base=base: self.handle_number_system(
                    selected_base
                ),
            )

            button.grid(row=0, column=column, padx=3, pady=3)

    def handle_number_system(self, base):
        try:
            self.calculator.set_number_system(base)
            self.expression_value.set('')
            self.result_show = False
            self.update_hex_buttons()
            self.update_input_buttons()
            self.update_display()

        except ValueError as error:
            self.show_error(error)

    def create_display(self):
        expression = tk.Label(
            self.window,
            textvariable=self.expression_value,
            anchor='e',
            font=('Arial', 12),
            width=20,
        )

        expression.grid(
            row=1, column=0, columnspan=4, padx=10, pady=(10, 0), sticky='e'
        )

        display = tk.Entry(
            self.window,
            textvariable=self.display_value,
            justify='right',
            font=('Arial', 20),
            width=15,
            state='readonly',
        )

        display.grid(row=2, column=0, columnspan=4, padx=10, pady=10)

    def start_new_input_if_needed(self):
        if self.result_show:
            expression = self.expression_value.get()
            result = self.display_value.get()

            self.expression_value.set(f'{expression} = {result}')

            self.calculator.clear()
            self.result_show = False

    def create_buttons(self):
        buttons = [
            ('7', 1, 0),
            ('8', 1, 1),
            ('9', 1, 2),
            ('/', 1, 3),
            ('4', 2, 0),
            ('5', 2, 1),
            ('6', 2, 2),
            ('*', 2, 3),
            ('1', 3, 0),
            ('2', 3, 1),
            ('3', 3, 2),
            ('-', 3, 3),
            ('0', 4, 0),
            ('.', 4, 1),
            ('C', 4, 2),
            ('+', 4, 3),
            ('<Back', 5, 0),
            ('+/-', 5, 1),
            ('1/x', 5, 2),
            ('=', 5, 3),
        ]

        for text, row, column in buttons:
            if text.isdigit():
                command = lambda digit=text: self.handle_digit(digit)
            elif text == '.':
                command = self.handle_decimal_point
            elif text == 'C':
                command = self.handle_clear
            elif text == '<Back':
                command = self.handle_backspace
            elif text == '+/-':
                command = self.handle_change_sign
            elif text == '1/x':
                command = self.handle_reciprocal
            else:
                command = lambda operation=text: self.handle_operation(operation)

            button = tk.Button(
                self.window, text=text, width=5, height=2, command=command
            )

            if text.isdigit():
                self.numeric_buttons[text] = button

            if text == '.':
                self.decimal_point_button = button

            button.grid(row=row + 2, column=column, padx=3, pady=3)

    def create_hex_buttons(self):
        hex_frame = tk.Frame(self.window)
        hex_frame.grid(row=8, column=0, columnspan=4, padx=3, pady=3)

        for index, digit in enumerate('ABCDEF'):
            button = tk.Button(
                hex_frame,
                text=digit,
                width=5,
                height=2,
                state='disabled',
                command=lambda value=digit: self.handle_hex_digit(value),
            )

            button.grid(row=index // 4, column=index % 4, padx=3, pady=3)

            self.hex_buttons.append(button)

    def handle_digit(self, digit):
        try:
            self.start_new_input_if_needed()

            self.calculator.input_digit(digit)
            self.update_display()

        except ValueError as error:
            self.show_error(error)

    def handle_hex_digit(self, digit):
        self.handle_digit(digit)

    def update_hex_buttons(self):
        is_hex_mode = (
            self.calculator.get_number_system() == NumberSystemConverter.HEXADECIMAL
        )

        state = 'normal' if is_hex_mode else 'disabled'

        for button in self.hex_buttons:
            button.config(state=state)

    def update_input_buttons(self):
        current_base = self.calculator.get_number_system()
        
        for digit, button in self.numeric_buttons.items():
            if current_base == NumberSystemConverter.BINARY:
                is_available = digit in ('0', '1')
            else: 
                is_available = True
                
            state = 'normal' if is_available else 'disabled'
            button.config(state=state)
            
        if self.decimal_point_button is not None:
            if current_base == NumberSystemConverter.DECIMAL:
                self.decimal_point_button.config(state='normal')
            else:
                self.decimal_point_button.config(state='disabled')
    
    def handle_decimal_point(self):
        try:
            self.start_new_input_if_needed()

            self.calculator.input_decimal_point()
            self.update_display()

        except ValueError as error:
            self.show_error(error)

    def handle_clear(self):
        self.calculator.clear()
        self.expression_value.set('')
        self.result_show = False
        self.update_display()

    def handle_backspace(self):
        self.calculator.delete_last_symbol()
        self.update_display()

    def handle_change_sign(self):
        try:
            self.calculator.change_sign_current()
            self.update_display()
        except ValueError as error:
            self.show_error(error)

    def handle_reciprocal(self):
        try:
            self.calculator.reciprocal_current()
            self.update_display()
        except ValueError as error:
            self.show_error(error)

    def handle_operation(self, operation):
        try:
            if operation == '=':
                has_operation = self.calculator.current_operation is not None

                is_repeat = (
                    not has_operation
                    and self.result_show
                    and self.calculator.last_operation is not None
                )

                if is_repeat:
                    first_value = self.calculator.get_display_value()
                    last_operation_data = self.calculator.get_last_operation_display()

                    if last_operation_data is None:
                        raise ValueError('No previous operation')

                    last_operation, last_operand = last_operation_data

                    result = self.calculator.calculate_current()

                    self.expression_value.set(
                        f'{first_value} {last_operation} {last_operand}'
                    )

                else:
                    second_value = self.calculator.get_display_value()
                    result = self.calculator.calculate_current()

                    expression = self.expression_value.get()

                    if has_operation:
                        self.expression_value.set(f'{expression} {second_value}')
                    else:
                        self.expression_value.set(result)

                self.display_value.set(result)
                self.result_show = True

            else:
                first_value = self.calculator.get_display_value()
                self.calculator.set_operation(operation)

                self.expression_value.set(f'{first_value} {operation}')
                self.result_show = False

                self.update_display()

        except ValueError as error:
            self.show_error(error)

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
