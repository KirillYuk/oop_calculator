from app.calculator import Calculator
from app.number_system import NumberSystemConverter


def main():
    calculator = Calculator()

    number_systems = {
        'dec': (NumberSystemConverter.DECIMAL, 'Decimal'),
        'bin': (NumberSystemConverter.BINARY, 'Binary'),
        'hex': (NumberSystemConverter.HEXADECIMAL, 'Hexadecimal'),
    }

    print('Calculator')
    print('Commands:')
    print('digits: 0-9, A-F')
    print('number systems: dec, bin, hex')
    print('operations: +, -, *, /, +/-, 1/x')
    print('other commands: ., =, C, back, q=exit')

    while True:
        command = input('>> ').strip().lower()

        if command == 'q':
            break

        try:
            if command in number_systems:
                base, mode_name = number_systems[command]
                calculator.set_number_system(base)
                print(f'{mode_name} mode')
            elif command.isdigit() or (
                calculator.get_number_system() == NumberSystemConverter.HEXADECIMAL
                and command
                and all(character in '0123456789abcdef' for character in command)
            ):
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
