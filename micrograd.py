class Value:
    def __init__(self, data):
        self.data = data
    
    def __repr__(self):
        return f"Value(data={self.data})"

    # dunder method (double underscore).
    def __add__(self, other): 
        print("My addition method was called!")
        return Value(self.data + other.data)

    def __sub__(self, other): 
            return Value(self.data - other.data)

    def __mul__(self, other): 
                return Value(self.data * other.data)

a = Value(2)
b = Value(3)


c = a-b
print(c)