import csv
from datetime import datetime
import re
import sys
import pandas as pd



def main():
    print("\n"+("-"*60))
    print("Welcome to Expense Tracker!")
    while True:
        choosed=start()
        match choosed:
            case 1:
                choice_1()

            case 2:
                choice_2()

            case 3:
                choice_3()

            case 4:
                choice_4()

            case 5:
                sys.exit()



def start():
     print("-"*60)
     print("""1. Add Expense
2. View Expenses
3. View Summary
4. Export to Excel file
5. Exit""")

     try:
        choice=int(input("Enter Choice: ").strip())
        if choice in range(1,6):
            return choice

        else:
            print("\n🚩🚩 Please enter a valid choice from 1 1o 5.")
     except ValueError:
        print("\n🚩🚩 Please enter a number from 1 1o 5.")


def choice_1():
    data = collect_data()
    write_data(data)
    print("\n✅ Expense recorded successfully!")

def choice_2():
    print("-" * 60)
    try:
        with open("expenses.csv", newline="") as file:
            reader = csv.DictReader(file)
            print(f"\n{'Amount':<10}{'Category':<20}{'Description':<20}{'Date'}")
            print("-" * 60)
            for row in reader:
                print(f"{row['amount']:<10}{row['category']:<20}{row['description']:<20}{row['date']}")
    except FileNotFoundError:
        print("🚩 File not found. Make sure you have entered epenses.")


def write_data(data, filename="expenses.csv"):
    with open(filename, "a", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=["amount", "category", "description", "date"])
        if file.tell() == 0:
            writer.writeheader()
        writer.writerow(data)

def collect_data(input_func=input):

    while True:
        try:
            amount = float(input_func("Amount(Rs.):"))
            break
        except ValueError:
            print("\n🚩🚩 Please enter the amount in correct format (e.g: 100).")

    categories = {
        1: "Food",
        2: "Clothes",
        3: "Rent",
        4: "Transportation",
        5: "Entertainment",
        6: "Health",
        7: "Miscellaneous"
    }

    while True:
        print("""1.Food
2.Clothes
3.Rent
4.Transportation
5.Entertainment
6.Health
7.Miscellaneous""")
        try:
            category = int(input_func("\nChoose the category of your expense:"))
            if category in categories:
                category_name = categories[category]
                break
            else:
                print("\n🚩🚩 Please choose a valid category from 1 to 7.")
        except ValueError:
            print("\n🚩🚩 Please enter a number from 1 to 7.")

    description = input_func("Description (Optional): ")
    date = input_func("YYYY-MM-DD, press Enter for today: ")

    if not date:
        date = datetime.today().strftime('%Y-%m-%d')
    elif not re.fullmatch(r"^\d{4}-(0[1-9]|1[0-2])-(0[1-9]|[12]\d|3[01])$", date):
        date = input_func("Please enter date in the correct format (YYYY-MM-DD): ")

    return {
        "amount": amount,
        "category": category_name,
        "description": description,
        "date": date
    }




def choice_3():
    print("-"*30, "Summary", "-"*30)
    while True:

        print("""1. Yearly
2. Monthly
3. Category-wise""")
        try:
            type=int(input("Choose the type of summary:"))
            if type in range(1,4):
                break
            else:
                print("\n🚩🚩 Please choose a valid category from 1 to 3.")

        except ValueError:
            print("\n🚩🚩 Please enter a number from 1 to 3.")

    match type:
        case 1:
            yearly()
        case 2:
            monthly()
        case 3:
            category_wise()



def yearly():
    while True:
        year= input("Enter the year:")
        if re.fullmatch(r"^\d{4}$", year):
            break
        else:
            print("🚩🚩 Please enter a valid year. (E.g: 2022)")
    print(f"{'-'*30} Expense Summary by Year: {year} {'-'*30}")

    total=0

    with open("expenses.csv", newline="") as file:
        reader = csv.DictReader(file)
        print(f"\n{'SN.':<6}{'Amount':<12}{'Category':<20}{'Description':<20}{'Date'}")
        print("-" * 70)
        i=1
        for row in reader:
            date = row["date"]
            date = datetime.strptime(date, "%Y-%m-%d")
            if date.year == int(year):
                total += float(row["amount"])
                print(f"{i:<6}{row['amount']:<12}{row['category']:<20}{row['description']:<20}{row['date']}")
                print("-" * 70)
                i+=1

    print(f"\nTotal expense: Rs. {total:.2f}")
    input("\nPress Enter to return to the menu...")


def monthly():
    while True:

        year= input("Enter the year (E.g: 2022):")
        month= input("Enter the month (E.g: 07):")
        if (re.fullmatch(r"^(0[1-9]|1[0-2])$", month) and re.fullmatch(r"^\d{4}$", year)):
            break
        else:
            print("🚩🚩 Either your year or month is invalid.")

    print(f"{'-'*30} Expense Summary by Month: {year} {month} {'-'*30}")

    total=0

    with open("expenses.csv", newline="") as file:
        reader = csv.DictReader(file)
        print(f"\n{'SN.':<6}{'Amount':<12}{'Category':<20}{'Description':<20}{'Date'}")
        print("-" * 70)
        i=1
        for row in reader:
            date = row["date"]
            date = datetime.strptime(date, "%Y-%m-%d")
            if date.year == int(year) and date.month == int(month):
                total += float(row["amount"])
                print(f"{i:<6}{row['amount']:<12}{row['category']:<20}{row['description']:<20}{row['date']}")
                print("-" * 70)
                i+=1

    print(f"\nTotal expense: Rs. {total:.2f}")

    input("\nPress Enter to return to the menu...")


def category_wise():
    categories = {
        1: "Food",
        2: "Clothes",
        3: "Rent",
        4: "Transportation",
        5: "Entertainment",
        6: "Health",
        7: "Miscellaneous"
    }

    while True:
        print("-"*60)
        print("""1.Food
2.Clothes
3.Rent
4.Transportation
5.Entertainment
6.Health
7.Miscellaneous""")
        try:
            category = int(input("\nChoose the category:"))
            if category in categories:
                category_name = categories[category]
                break
            else:
                print("\n🚩🚩 Please choose a valid category from 1 to 7.")
        except ValueError:
            print("\n🚩🚩 Please enter a number from 1 to 7.")


    print(f"{'-'*30} Expense Summary by Category: {category_name} {'-'*30}")

    total=0

    with open("expenses.csv", newline="") as file:
        reader = csv.DictReader(file)
        print(f"\n{'SN.':<6}{'Amount':<12}{'Description':<20}{'Date'}")
        print("-" * 70)
        i=1
        for row in reader:

            if row['category'] == category_name:
                total += float(row["amount"])
                print(f"{i:<6}{row['amount']:<12}{row['description']:<20}{row['date']}")
                print("-" * 70)
                i+=1

    print(f"\nTotal expense: Rs. {total:.2f}")
    input("\nPress Enter to return to the menu...")

def choice_4():
     df = pd.read_csv("expenses.csv")
     df.to_excel("expenses.xlsx", index=False, engine='openpyxl')
     print("\n"+("-"*60))
     print("✅Your excel file has been created with the name 'expenses.xlsx'")
     input("\nPress Enter to return to the menu...")

if __name__ == "__main__":
    main()





