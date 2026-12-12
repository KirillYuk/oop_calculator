import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app.calculator import Calculator
from app.number_system import NumberSystemConverter


def enter_number(calculator, number):
    for digit in str(number):
        calculator.input_digit(digit)


def calculate(first, operation, second, base=NumberSystemConverter.DECIMAL):
    calculator = Calculator()
    if base != NumberSystemConverter.DECIMAL:
        calculator.set_number_system(base)
    enter_number(calculator, first)
    calculator.set_operation(operation)
    enter_number(calculator, second)
    return calculator.calculate_current()


def expect_error(action):
    try:
        action()
    except ValueError:
        return 'error'
    return 'no error'


def check_editing():
    calculator = Calculator()
    enter_number(calculator, '123')
    calculator.delete_last_symbol()
    return calculator.get_display_value()


def check_clear():
    calculator = Calculator()
    enter_number(calculator, '123')
    calculator.clear()
    return calculator.get_display_value()


def check_decimal_input():
    calculator = Calculator()
    enter_number(calculator, '1')
    calculator.input_decimal_point()
    enter_number(calculator, '5')
    calculator.input_decimal_point()
    return calculator.get_display_value()


def check_repeated_equals():
    calculator = Calculator()
    enter_number(calculator, '12')
    calculator.set_operation('+')
    enter_number(calculator, '3')
    results = [calculator.calculate_current() for _ in range(3)]
    return ', '.join(results)


def check_new_number_after_result():
    calculator = Calculator()
    enter_number(calculator, '2')
    calculator.set_operation('+')
    enter_number(calculator, '3')
    calculator.calculate_current()
    calculator.input_digit('7')
    return calculator.get_display_value()


def check_sign():
    calculator = Calculator()
    calculator.change_sign_current()
    enter_number(calculator, '5')
    return calculator.get_display_value()


def check_reciprocal():
    calculator = Calculator()
    enter_number(calculator, '4')
    calculator.reciprocal_current()
    return calculator.get_display_value()


def check_mode_change():
    calculator = Calculator()
    calculator.input_digit('1')
    calculator.set_number_system(NumberSystemConverter.BINARY)
    return calculator.get_display_value(), calculator.get_number_system()


def check_input_limit():
    calculator = Calculator()
    enter_number(calculator, '123456789012345')
    error = expect_error(lambda: calculator.input_digit('6'))
    return error, calculator.get_display_value()


def check_binary_rejects_two():
    calculator = Calculator()
    calculator.set_number_system(NumberSystemConverter.BINARY)
    return expect_error(lambda: calculator.input_digit('2'))


def check_overflow():
    calculator = Calculator()
    return expect_error(lambda: calculator._from_decimal(float('inf')))


def run():
    checks = [
        (check_editing, '12'),
        (check_clear, ''),
        (check_decimal_input, '1.5'),
        (lambda: calculate('6', '+', '7'), '13'),
        (lambda: calculate('9', '-', '4'), '5'),
        (lambda: calculate('6', '*', '7'), '42'),
        (lambda: calculate('8', '/', '2'), '4'),
        (lambda: expect_error(lambda: calculate('1', '/', '0')), 'error'),
        (check_sign, '-5'),
        (check_reciprocal, '0.25'),
        (lambda: calculate('1', '/', '3'), '0.333333333333333'),
        (check_repeated_equals, '15, 18, 21'),
        (check_new_number_after_result, '7'),
        (check_mode_change, ('', NumberSystemConverter.BINARY)),
        (lambda: calculate('1010', '+', '1', 2), '1011'),
        (lambda: calculate('A', '+', '5', 16), 'F'),
        (check_binary_rejects_two, 'error'),
        (check_input_limit, ('error', '123456789012345')),
        (lambda: calculate('100000000000000', '*', '1000000'), '1e+20'),
        (check_overflow, 'error'),
    ]

    passed = 0
    errors = 0

    for check, expected in checks:
        try:
            if check() == expected:
                passed += 1
            else:
                errors += 1
        except Exception:  # noqa: BLE001
            errors += 1

    print(f'Passed: {passed}; errors: {errors}')


if __name__ == '__main__':
    run()
