
class Calculator:

    def __init__(self):
        self.result = 0
    
    def plus(self, n):
        self.result += n
    
    def minus(self, n):
        self.result -= n
    
    def multiply(self, n):
        self.result *= n
    
    def part(self, n):
        if (n != 0):
            self.result /= n

calc = Calculator()
calc.plus(10)
print(calc.result)
calc.minus(3)
print(calc.result)
