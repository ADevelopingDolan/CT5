
def main():
    years = int(input("Enter the number of years: "))
    rainfall = 0
    for year in range(years):
        for month in range(11):
            #rainfall.append(float(input("Enter the rainfall for month " + str(month + 1) + " in year " + str(year + 1))))
            while True:
                try:
                    rainfall += float(input("Enter the rainfall for month " + str(month + 1) + " in year " + str(year + 1) + ": "))
                    break
                except ValueError:
                    print("Invalid input, try again. Please enter a float.")
    months = years * 12
    avg_rainfall = rainfall / months
    print("Total inches of rainfall: "  + str(rainfall))
    print("Total number of months: "  + str(months))
    print("Average inches of rainfall: "  + str(avg_rainfall))
        

if __name__ == "__main__":
    main()