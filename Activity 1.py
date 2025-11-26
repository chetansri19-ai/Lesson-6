a=10
b=12
c=0

if a and b and c:
    print("All variables are true")
else:
    print("At least one variable is false")
if a or b or c:
    print("At least one variable is true")
else:
    print("All variables are false")
if not c:
    print("Variable c is false")
else:
    print("Variable c is true")
if not a:
    print("Variable a is false")
else:
    print("Variable a is true")
if a>0 or b>0 or c>0:
    print("At least one variable is greater than zero")
else:
    print("No variable is greater than zero")