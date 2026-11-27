from app.calculator import Calculator


def main():
    calculator = Calculator()

    print('Calculator')
    print('q: exit')

    while True:
        first_input = input('first num: ')

        if first_input.lower() == "q":
            break

        second_input = input('second num: ')
        operation = input('operation (+, -, *, /): ')

        try:
            first_number = float(first_input)
            second_number = float(second_input)

            result = calculator.calculate(first_number, second_number, operation)

            print(f"result: {result}")

        except ValueError as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    main()
