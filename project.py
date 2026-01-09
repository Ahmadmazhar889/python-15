class expression:
    def __init__(self, num1, num2, num3):
        self.num1 = num1
        self.num2 = num2
        self.num3 = num3
    def calculate(self):
        sum_result = self.num1 + self.num2 + self.num3
        return sum_result
e1=expression(2, 3, 4)
result = e1.calculate()
print("Sum:", result)
    
