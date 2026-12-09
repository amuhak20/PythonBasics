from OopsDemo import Calculator


class ChildImpl(Calculator):
    num2 = 200
    def __init__(self):
        Calculator.__init__(self, 20, 30)
        print("Child class constructor called")

    def summation(self):
        return self.num2 + self.num + self.add()
obj = ChildImpl()
print(obj.summation())