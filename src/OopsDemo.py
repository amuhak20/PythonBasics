class Calculator:
    num = 100
    def __init__(self, a, b):
        print("Called Automatically")
        self.firstnumber = a
        self.secondnumber = b

    def calc(self):
        print("I am in method now inside class")

    def add(self):
        return self.firstnumber + self.secondnumber + self.num

calc = Calculator(2, 3)
calc.calc()
print(calc.add())

calc1 = Calculator(4, 5)
calc1.calc()
print(calc1.add())