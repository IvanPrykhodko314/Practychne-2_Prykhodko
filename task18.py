calc = lambda a, b, op: a+b if op == "+" else (a-b if op == "-" else (a*b if op == "*" else (a/b if op == "/" and b != 0 else "Error")))
print(calc(5, 6, "*"))