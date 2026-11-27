from app.calculator import Calculator


def main():
    calculator = Calculator()

    print('Calculator')
    print('q: exit')

    while True:
        first_input = input('first num: ')

        if first_input.lower() == 'q':
            break

        try:
            first_number = float(first_input)
            operation = input('operation (+, -, *, /, +/-, 1/x): ').strip().lower()

            if operation == '+/-':
                result = calculator.change_sign(first_number)
            elif operation == '1/x':
                result = calculator.reciprocal(first_number)
            elif operation in ('+', '-', '*', '/'):
                second_input = input('second num: ')
                second_number = float(second_input)

                result = calculator.calculate(first_number, second_number, operation)
            else:
                raise ValueError('Unknown operation')

            print(f'result: {result}')

        except ValueError as error:
            print(f'Error: {error}')


if __name__ == '__main__':
    main()
