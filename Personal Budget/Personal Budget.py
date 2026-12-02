# This is another program I made back when Python 2 was a thing. Converted into Python 3.
x = 1 + 1
y = 2 + x
print(y)

i1 = input("Enter Item 1: ")
m1 = float(input(f"{i1}'s Monthly Amount: "))
y1 = m1 * 12

i2 = input("Enter Item 2: ")
m2 = float(input(f"{i2}'s Monthly Amount: "))
y2 = m2 * 12

i3 = input("Enter Item 3: ")
m3 = float(input(f"{i3}'s Monthly Amount: "))
y3 = m3 * 12

i4 = input("Enter Item 4: ")
m4 = float(input(f"{i4}'s Monthly Amount: "))
y4 = m4 * 12

i5 = input("Enter Item 5: ")
m5 = float(input(f"{i5}'s Monthly Amount: "))
y5 = m5 * 12

i6 = input("Enter Item 6: ")
m6 = float(input(f"{i6}'s Monthly Amount: "))
y6 = m6 * 12

print()
print("Robert's Monthly Budget")
print("=" * 56)
print("{:20} {:20} {:10}".format("Item", "Month", "Year"))
print("=" * 56)
print("{:20} ${:19.2f} ${:10.2f}".format(i1, m1, y1))
print("{:20} ${:19.2f} ${:10.2f}".format(i2, m2, y2))
print("{:20} ${:19.2f} ${:10.2f}".format(i3, m3, y3))
print("{:20} ${:19.2f} ${:10.2f}".format(i4, m4, y4))
print("{:20} ${:19.2f} ${:10.2f}".format(i5, m5, y5))
print("{:20} ${:19.2f} ${:10.2f}".format(i6, m6, y6))
print()
t = "Total"
print("{:20} ${:19.2f} ${:10.2f}".format(
    t,
    m1 + m2 + m3 + m4 + m5 + m6,
    y1 + y2 + y3 + y4 + y5 + y6
))