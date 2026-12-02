# This was my first full program following the traditional "Hello World" program.
# This code was originally written in Python 2, but has been converted to Python 3.
x = 1 + 1
y = 2 + x
print(y)
print(y * 3)

p = 5.00
t = 0.69

print("                 Robert's Pizza Menu ")
print("_" * 56)
print(" ")

print("{:46} ${:.2f}".format("Cheese Pizza", p))
i = "- Ingredients: "
c = "cheese, sauce and crust."
print(i + "Cheese, sauce and crust.")
print(" ")

print("{:46} ${:.2f}".format("Bacon Pizza", p + t))
print(i + "Bacon, " + c)
print(" ")

print("{:46} ${:.2f}".format("Bacon & Pepperoni Pizza", p + t + t))
print(i + "Bacon, Pepperoni, " + c)
print(" ")

print("{:46} ${:.2f}".format("Bacon, Pepperoni & Sausage Pizza", p + t + t + t))
print(i + "Bacon, Pepperoni, Pork, " + c)
print(" ")

print("{:46} ${:.2f}".format("Meat Lover's Pizza", 8.00))
print(i + "Bacon, Ham, Pork, Pepperoni, Beef, " + c)