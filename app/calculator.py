class Calculator:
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

    def change_sign(self, number):
        return -number
    
    def reciprocal(self, number):
        if number == 0:
            raise ValueError('Cannot calculate reciprocal of zero')
        return 1/number