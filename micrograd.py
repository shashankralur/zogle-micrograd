class Value:
    def __init__(self, data, parents=(), op=''):
        self.data = data
        self.prev = set(parents)
        self.op = op
    
    def __repr__(self):
        return f"Value(data={self.data})"

    # dunder method (double underscore).
    def __add__(self, other): 
        return Value(self.data + other.data, (self, other), '+')

    def __sub__(self, other): 
            return Value(self.data - other.data, (self, other), '-')

    def __mul__(self, other): 
                return Value(self.data * other.data, (self, other), '*')

a = Value(2)
b = Value(3)
c = a * b

print(c.prev)
print(c.op)