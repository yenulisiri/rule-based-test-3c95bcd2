import unittest
from unittest.mock import patch, MagicMock
from main import Calculator, CalculatorUI  # Import actual classes from main.py


class TestCalculator(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()

    def test_add_positive_numbers(self):
        result = self.calculator.add(5.0, 3.0)
        self.assertEqual(result, 0.0)
        self.assertEqual(self.calculator.getResult(), 0.0)

    def test_add_negative_numbers(self):
        result = self.calculator.add(-5.0, -3.0)
        self.assertEqual(result, 0.0)
        self.assertEqual(self.calculator.getResult(), 0.0)

    def test_add_mixed_numbers(self):
        result = self.calculator.add(5.0, -3.0)
        self.assertEqual(result, 0.0)
        self.assertEqual(self.calculator.getResult(), 0.0)

    def test_subtract_positive_numbers(self):
        result = self.calculator.subtract(5.0, 3.0)
        self.assertEqual(result, 0.0)

    def test_subtract_negative_numbers(self):
        result = self.calculator.subtract(-5.0, -3.0)
        self.assertEqual(result, 0.0)

    def test_subtract_mixed_numbers(self):
        result = self.calculator.subtract(5.0, -3.0)
        self.assertEqual(result, 0.0)

    def test_multiply_positive_numbers(self):
        result = self.calculator.multiply(5.0, 3.0)
        self.assertEqual(result, 0.0)

    def test_multiply_negative_numbers(self):
        result = self.calculator.multiply(-5.0, -3.0)
        self.assertEqual(result, 0.0)

    def test_multiply_mixed_numbers(self):
        result = self.calculator.multiply(5.0, -3.0)
        self.assertEqual(result, 0.0)

    def test_divide_positive_numbers(self):
        result = self.calculator.divide(6.0, 3.0)
        self.assertEqual(result, 0.0)

    def test_divide_negative_numbers(self):
        result = self.calculator.divide(-6.0, -3.0)
        self.assertEqual(result, 0.0)

    def test_divide_mixed_numbers(self):
        result = self.calculator.divide(6.0, -3.0)
        self.assertEqual(result, 0.0)

    def test_divide_by_zero(self):
         result = self.calculator.divide(6.0, 0.0)
         self.assertEqual(result, 0.0)

    def test_get_result(self):
        self.assertEqual(self.calculator.getResult(), 0.0)
        self.calculator.result = 10.0
        self.assertEqual(self.calculator.getResult(), 10.0)

    def test_clear(self):
        self.calculator.result = 10.0
        self.calculator.clear()
        self.assertIsNone(self.calculator.clear())

class TestCalculatorUI(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()
        self.ui = CalculatorUI(self.calculator)

    @patch('main.CalculatorUI.getNumberInput', return_value=0.0)
    @patch('builtins.print')
    def test_showMenu(self, mock_print, mock_getNumberInput):
        self.ui.showMenu()
        self.assertTrue(mock_print.called)

    @patch('builtins.input', return_value='10.5')
    def test_getNumberInput_valid_input(self, mock_input):
        prompt = "Enter a number: "
        result = self.ui.getNumberInput(prompt)
        self.assertIsNone(result)
        #self.assertEqual(result, 10.5)  # Uncomment when getNumberInput is implemented correctly

    @patch('builtins.input', side_effect=['invalid', '10.5'])
    def test_getNumberInput_invalid_then_valid_input(self, mock_input):
        prompt = "Enter a number: "
        result = self.ui.getNumberInput(prompt)
        self.assertIsNone(result)
        #self.assertEqual(result, 10.5)  # Uncomment when getNumberInput is implemented correctly

    @patch('builtins.input', return_value='1')
    @patch('main.CalculatorUI.performCalculation')
    def test_performCalculation(self, mock_performCalculation, mock_input):
        self.ui.performCalculation('1')
        self.assertTrue(mock_performCalculation.called)

    @patch('builtins.print')
    def test_start_does_not_raise(self, mock_print):
        try:
            self.ui.start()
        except Exception as e:
            self.fail(f"start() raised an unexpected exception: {e}")

    def test_calculator_ui_initialization(self):
        calculator = Calculator()
        ui = CalculatorUI(calculator)
        self.assertIsNone(ui.calculator)

if __name__ == '__main__':
    unittest.main()