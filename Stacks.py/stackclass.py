class stack:
    def __init__(self, size):
        self.stack = []
        self.size = []

    def push(self,value):
        if len(self.stack) == self.size:
            print("stack overflow")
        else:
            self.stack.append(value)
            print(value, "pushed")


    def pop(self):
        if len(self.stack) ==0:
            print("stack underflow")
        else:
            print(self.stack.pop(),"popped")

    def peek(self):
       if len(self.stack) ==0:
            print("top:",self.stack[-1])


    def isempty(self):
        return len(self.stack) == self.size
    
    def isfull(self):
        return len(self.stack) == self.size

    def display(self):
        print("stack:", self.stack)

s = stack(3)

s.push(10)
s.push(20)
s.push(30)
s.push(40)

s.display()

s.pop()
s.peek()

print("empty?",s.isempty())
print("full?",s.isfull())