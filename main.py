num = input("Enter a number: ")
space = (int(num) - 1)
star = 1
for i in range(1, int(num) + 1):
    print(" " * space + "*" * star)
    space -= 1
    star += 1