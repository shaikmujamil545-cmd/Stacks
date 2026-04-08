stack = [10, 20, 30, 40, 50]
if len (stack) ==0:
    print("stack underflow")

else:
    removed = stack.pop()
    print("pop elements:",removed)

print("stack after non:",stack)