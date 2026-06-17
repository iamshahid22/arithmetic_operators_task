#take two nums as input from user
first = float(input("Enter the first num: "))
second = float(input("Enter the second num: "))

sum = first + second
diff = first - second
mul = first * second

if second == 0:
    div = "Error, cannot division by zero"
    
else:
    div = first / second
    
print("Arithmetic results")
print(f"Addition:",{sum})
print(f"Subtraction:",{diff})
print(f"Multiplication:",{mul})
print(f"Division:",{div})