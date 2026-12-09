def star_pyramid():
    rows = int(input("Enter the number of rows: "))

    for i in range(rows):
        print("*" * (i + 1)) #python code starts from 0, so we add 1 to get the correct number of stars

def rstar_pyramid():
    rows = int(input("Enter the number of rows: "))

    for i in range(rows):
        print("*" * (rows - i))


star_pyramid()
rstar_pyramid()
