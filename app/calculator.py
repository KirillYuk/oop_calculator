import math

from app.number_system import NumberSystemConverter
from app.operations import ArithmeticOperations


class Calculator:
    MAX_INPUT_DIGITS = 15

    def __init__(self):
        self.current_input = ''
        self.previous_value = None
        self.current_operation = None
        self.just_calculated = False

        self.last_operation = None
        self.last_operand = None

        self.number_system_converter = NumberSystemConverter()
        self.arithmetic_operations = ArithmeticOperations()
        self.current_base = NumberSystemConverter.DECIMAL

    def clear(self):
        self.current_input = ''
        self.previous_value = None
        self.current_operation = None
        self.just_calculated = False
        self.last_operation = None
        self.last_operand = None

    def get_display_value(self):
        return self.current_input

    def get_number_system(self):
        return self.current_base

    def get_last_operation_display(self):
        if self.last_operation is None:
            return None
        return (self.last_operation, self._from_decimal(self.last_operand))

    def set_number_system(self, base):
        supported_bases = (
            NumberSystemConverter.DECIMAL,
            NumberSystemConverter.BINARY,
            NumberSystemConverter.HEXADECIMAL,
        )

        if base not in supported_bases:
            raise ValueError('Unknown number system')

        self.current_base = base
        self.clear()

    def input_digit(self, digit):
        if self.just_calculated:
            self.current_input = ''
            self.previous_value = None
            self.current_operation = None
            self.just_calculated = False

        digit = str(digit).upper()
        candidate = self.current_input + digit

        self._check_input_length(candidate)

        if self.current_base == NumberSystemConverter.DECIMAL:
            try:
                float(candidate)
            except ValueError:
                raise ValueError('Invalid decimal digit')
        else:
            if not self.number_system_converter.is_valid(candidate, self.current_base):
                raise ValueError('Invalid digit for current number system')

        self.current_input = candidate

    def input_decimal_point(self):
        if self.current_base != NumberSystemConverter.DECIMAL:
            raise ValueError('Decimal point is available only for decimal mode')

        if '.' not in self.current_input:
            if self.current_input in ('', '-'):
                self.current_input += '0'
            self.current_input += '.'

    def delete_last_symbol(self):
        self.current_input = self.current_input[:-1]

    def change_sign_current(self):
        if self.current_input == '':
            self.current_input = '-'
            return

        if self.current_input.startswith('-'):
            self.current_input = self.current_input[1:]
        else:
            self.current_input = '-' + self.current_input

    def reciprocal_current(self):
        if self.current_input == '':
            raise ValueError('Enter a number first')

        number = self._to_decimal(self.current_input)
        result = self.reciprocal(number)
        self.current_input = self._from_decimal(result)

    def set_operation(self, operation):
        if self.current_input == '':
            raise ValueError('Enter a number first')

        self.previous_value = self._to_decimal(self.current_input)
        self.current_operation = operation
        self.current_input = ''
        self.just_calculated = False

    def calculate_current(self):
        if self.previous_value is None:
            if self.current_input == '':
                raise ValueError('Enter a number first')

            if self.just_calculated and self.last_operation is not None:
                first_number = self._to_decimal(self.current_input)

                result = self.calculate(
                    first_number, self.last_operand, self.last_operation
                )

                formatted_result = self._from_decimal(result)
                self.current_input = formatted_result
                self.just_calculated = True

                return self.current_input

            self.just_calculated = True
            return self.current_input

        if self.current_input == '':
            raise ValueError('Enter the second number')

        second_number = self._to_decimal(self.current_input)

        result = self.calculate(
            self.previous_value, second_number, self.current_operation
        )

        formatted_result = self._from_decimal(result)

        self.last_operation = self.current_operation
        self.last_operand = second_number
        self.current_input = formatted_result
        self.previous_value = None
        self.current_operation = None
        self.just_calculated = True

        return self.current_input

    def calculate(self, first_number, second_number, operation):
        if operation == '+':
            return self.add(first_number, second_number)

        if operation == '-':
            return self.subtract(first_number, second_number)

        if operation == '*':
            return self.multiply(first_number, second_number)

        if operation == '/':
            return self.divide(first_number, second_number)

        raise ValueError('Unknown operation')

    def add(self, first_number, second_number):
        return self.arithmetic_operations.add(first_number, second_number)

    def subtract(self, first_number, second_number):
        return self.arithmetic_operations.subtract(first_number, second_number)

    def multiply(self, first_number, second_number):
        return self.arithmetic_operations.multiply(first_number, second_number)

    def divide(self, first_number, second_number):
        return self.arithmetic_operations.divide(first_number, second_number)

    def change_sign(self, number):
        return self.arithmetic_operations.change_sign(number)

    def reciprocal(self, number):
        return self.arithmetic_operations.reciprocal(number)

    def _to_decimal(self, value):
        if self.current_base == NumberSystemConverter.DECIMAL:
            return float(value)
        return self.number_system_converter.to_decimal(value, self.current_base)

    def _from_decimal(self, value):
        if self.current_base == NumberSystemConverter.DECIMAL:
            value = float(value)

            if not math.isfinite(value):
                raise ValueError('Number is too large')

            nearest_integer = round(value)

            if math.isclose(value, nearest_integer, rel_tol=2e-15):
                value = float(nearest_integer)

            return format(value, '.15g')
        else:
            if not float(value).is_integer():
                raise ValueError('Fractional results are not supported in this mode')
            formatted_value = self.number_system_converter.from_decimal(
                int(value), self.current_base
            )

        self._check_input_length(formatted_value)
        return formatted_value

    def _check_input_length(self, value):
        digits = value.replace('-', '').replace('.', '')

        if len(digits) > self.MAX_INPUT_DIGITS:
            raise ValueError('Maximum number of digits reached')
