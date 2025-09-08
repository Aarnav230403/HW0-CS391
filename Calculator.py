# Class to support the basic arithmetic operations that CSVCalculatorHandler.py will call on
# Operations will include addition, subtraction, multiplication, division, and exponentials

class Calculator:
    
    def add(self, *values):
        result = 0.0
        for x in values:
            result += float(x)
        return result
    
    # Need to add iterator here as first number is relevant
    def subtract(self, *values):
        result = float(values[0])
        for x in values[1:]:
            result -= float(x)
        return result
    
    def multiply(self, *values):
        result = 1.0
        for x in values:
            result *= float(x)
        return result
    
    def divide(self, x, y):
        x = float(x)
        y = float(y)
        if y == 0.0:
            raise ZeroDivisionError("Cannot divide numbers by 0.")
        return x / y
    
    def exponentiate(self, x, y):
        return float(x) ** float(y)
