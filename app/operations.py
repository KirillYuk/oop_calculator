class ArithmeticOperations:
    def add(self, first_number, second_number):
        return first_number + second_number

    def subtract(self, first_number, second_number):
        return first_number - second_number

    def multiply(self, first_number, second_number):
        return first_number * second_number

    def divide(self, first_number, second_number):
        if second_number == 0:
            raise ValueError('You cannot divide by zero. Undefined')
        return first_number / second_number

    def change_sign(self, number):
        return -number

    def reciprocal(self, number):
        if number == 0:
            raise ValueError('Cannot calculate reciprocal of zero')
        return 1 / number
