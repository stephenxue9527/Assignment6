class Calculator:

    def add(self, x, y):
        """Return the sum of x and y."""
        return x + y

    def subtract(self, x, y):
        """Return the result of subtracting y from x."""
        return x - y

    def multiply(self, x, y):
        """Return the product of x and y."""
        return x * y

    def divide(self, x, y):
        """
        Return the result of dividing x by y.
        Raise ValueError if the denominator y is zero.
        """
        if y == 0:
            raise ValueError("Cannot divide by zero.")
        return x / y