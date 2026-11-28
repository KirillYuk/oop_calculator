from app.calculator import Calculator


def main():
    calculator = Calculator()

    print('Calculator')
    print('Commands:')
    print('digits: 0-9')
    print('operations: +, -, *, /, +/-, 1/x')
    print('other commands: ., =, C, back, q=exit')

    while True:
        command = input('>> ').strip().lower()

        if command == 'q':
            break

        try:
            if command.isdigit():
                calculator.input_digit(command)
            elif command == '.':
                calculator.input_decimal_point()
            elif command == '+/-':
                calculator.change_sign_current()
            elif command == '1/x':
                calculator.reciprocal_current()
            elif command in ('+', '-', '*', '/'):
                calculator.set_operation(command)
            elif command == '=':
                result = calculator.calculate_current()
                print(f'result: {result}')
            elif command == 'c':
                calculator.clear()
            elif command in ('back', 'backspace'):
                calculator.delete_last_symbol()
            else:
                print('Unknown command')
                continue

            print(f'display: {calculator.get_display_value()}')

        except ValueError as error:
            print(f'Error: {error}')


if __name__ == '__main__':
    main()
