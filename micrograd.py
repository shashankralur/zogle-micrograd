class Value:
    def __init__(self, data, _children=()):
        self.data = data
        self.prev = set(_children)
    
    def __repr__(self):
        return f"Value(data={self.data})"

    # dunder method (double underscore).
    def __add__(self, other): 
        return Value(self.data + other.data)

    def __sub__(self, other): 
            return Value(self.data - other.data)

    def __mul__(self, other): 
                return Value(self.data * other.data, (self, other))

a = Value(2)
b = Value(3)


c = a*b
print(c)