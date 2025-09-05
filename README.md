# EXPENSE TRACKER

## Video Demo:
https://youtu.be/QOcdX5zcVmk

## Description:
My CS50P Final Project is Expense Tracker. It lets the user add records of their expenses, shows the summary of their expenses, and allows them to extract the records in an Excel file. The operations supported by this project are:
1. Add Expense
2. View Expenses
3. View Summary
4. Export to Excel file
5. Exit

### Project Folder Structure:
1. project.py
2. test_project.py
3. requirements.txt
4. expenses.csv
5. expenses.xlsx

#### 1. project.py:
This file consists of following functions:

1. main(): This function displays a welcome message and loops over the start() function to choose an expense-related action, executing the corresponding function or exiting the program.

2. start(): This function displays a menu of options, takes user input, and returns a valid choice between 1 and 5, handling invalid or non-numeric input.

3. choice_1(): This function calls the collect_data() function, passes it return value to write_data() function and executes it.

4. collect_data(): This function takes and returns the amount, date, and description of expense from user and allows user to choose the category of expense, handling invalid or non-numeric input.

5. write_data(): This function saves the return values of collect_data() function into a csv file called "expenses.csv".

6. choice_2(): This function shows the data saved in the csv file in a structured format.

7. choice_3(): This function prompts the user to choose a type of summary—yearly, monthly, or category-wise—and calls the appropriate function accordingly.

8. yearly(): This function displays a detailed summary of all expenses for a user-specified year, including individual records and the total amount spent.

9. monthly(): This function displays a detailed summary of expenses for a specific month and year entered by the user, along with a total expense calculation.

10. category_wise(): This function asks the user to choose a category and then shows all expenses under that category, along with a total.

11. choice_4(): This function converts the contents of the CSV file into an Excel file named expenses.xlsx using pandas.

#### 2. test_project.py:
This file tests these 3 functions of project.py: start(), collect_data(), write_data() with the testing functions: test_start(), test_collect_data(), test_write_data() respectively.


#### 3. requirements.txt:
This file lists the library I used that needs to be installed with pip command i.e pandas.

#### 4. expenses.csv:
This is the csv file that saves the information of expenses.

#### 5. expenses.xlsx:
This is the excel file extracted from the csv file "expenses.csv".


