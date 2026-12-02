# This was one of the first few programs I wrote, back when Python 2 was a thing.
# This code has been converted to a cleaner version in Python 3.
x = 1 + 1
y = 2 + x
print(y)

n1 = input("What is your name? ")
n2 = input("Who is your least favorite person in the world? ")
n3 = input("Is your least favorite person a He or a She? ")
t1 = input("What is your favorite side at a fast food restaurant? ")
t2 = input("What is your favorite junk food? ")
t3 = input("What is your favorite thing to drink? ")
t4 = input("What is your favorite type of bread? ")
t5 = input("Finally, what is your favorite type of popcorn? ")

print()
print(f"{n1} hears someone at the door. It's {n2} with a pizza box.")
print(f"{n1} opens the pizza box and gasps!")
print(f"{n2} says {n3} made it with {n1}'s favorite toppings.")
print(f"It is a {t1} and {t2} pizza with {t3} sauce and {t4} dough.")
print(f"Topped with {t5} seasoning!")
print()
print(f"{n1} thanks {n2} for the thought and closes the door.")