exp = input("Expression: ").strip()
x, op, y = exp.split()

if op == "+":
    print(round(float(x) + float(y),1))
elif op == "-":
    print(round(float(x) - float(y),1))
elif op == "/":
    print(round(float(x) / float(y),1))
elif op == "*":
    print(round(float(x) * float(y),1))
else:
    print("Invalid Expression!")
