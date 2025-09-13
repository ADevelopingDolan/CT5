
def main():
    
    while True:
            try:
                books = int(input("Input the number of books you have purchased this month: "))
                break
            except ValueError:
                print("Invalid input, try again. Please enter an int.")
    if books < 2:
        points = 0
    elif books >= 2 and books < 4:
        points = 5
    elif books >= 4 and books < 6:
        points = 15
    elif books >= 6 and books < 8:
        points = 30
    elif books >= 8:
        points = 60
    print("Your number of points is " + str(points))


if __name__ == "__main__":
    main()