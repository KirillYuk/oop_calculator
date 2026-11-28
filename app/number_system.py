class NumberSystemConverter:
    DECIMAL = 10
    BINARY = 2
    HEXADECIMAL = 16

    def to_decimal(self, value, base):
        return int(value, base)

    def from_decimal(self, value, base):
        if base == self.DECIMAL:
            return str(value)

        if base == self.BINARY:
            return format(value, 'b')

        if base == self.HEXADECIMAL:
            return format(value, 'X')

        raise ValueError('Unknown number system')

    def is_valid(self, value, base):
        try:
            int(value, base)
            return True
        except ValueError:
            return False
