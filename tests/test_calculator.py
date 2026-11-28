from app.calculator import Calculator


def test_input_digits():
    calculator = Calculator()

    calculator.input_digit(1)
    calculator.input_digit(2)
    calculator.input_digit(3)

    assert calculator.get_display_value() == "123"


def test_delete_last_symbol():
    calculator = Calculator()

    calculator.input_digit(1)
    calculator.input_digit(2)
    calculator.input_digit(3)
    calculator.delete_last_symbol()

    assert calculator.get_display_value() == "12"


def test_clear():
    calculator = Calculator()

    calculator.input_digit(1)
    calculator.input_digit(2)
    calculator.clear()

    assert calculator.get_display_value() == ""


def test_decimal_point():
    calculator = Calculator()

    calculator.input_digit(1)
    calculator.input_decimal_point()
    calculator.input_digit(5)
    calculator.input_decimal_point()

    assert calculator.get_display_value() == "1.5"


def test_addition():
    calculator = Calculator()

    result = calculator.calculate(6, 7, "+")

    assert result == 13


def test_division_by_zero():
    calculator = Calculator()

    try:
        calculator.calculate(67, 0, "/")
        assert False
    except ValueError:
        assert True


if __name__ == "__main__":
    test_input_digits()
    test_delete_last_symbol()
    test_clear()
    test_decimal_point()
    test_addition()
    test_division_by_zero()

    print("All tests passed")
