employees = [
    {
        "employee_id": "E001",
        "employee_name": "Hemanth",
        "budget": 50000,
        "transportation": 8000,
        "accommodation": 12000,
        "food": 6000,
        "shopping": 5000,
        "activities": 4000
    },
    {
        "employee_id": "E002",
        "employee_name": "Charmi",
        "budget": 40000,
        "transportation": 7000,
        "accommodation": 10000,
        "food": 5000,
        "shopping": 12000,
        "activities": 3000
    },
    {
        "employee_id": "E003",
        "employee_name": "Siddarth",
        "budget": 45000,
        "transportation": 9000,
        "accommodation": 11000,
        "food": 7000,
        "shopping": 8000,
        "activities": 6000
    },
    {
        "employee_id": "E004",
        "employee_name": "Srisai",
        "budget": 30000,
        "transportation": 6000,
        "accommodation": 9000,
        "food": 5000,
        "shopping": 8000,
        "activities": 4000
    },
    {
        "employee_id": "E005",
        "employee_name": "Harini",
        "budget": 55000,
        "transportation": 10000,
        "accommodation": 15000,
        "food": 8000,
        "shopping": 7000,
        "activities": 5000
    },
    {
        "employee_id": "E006",
        "employee_name": "Suchith",
        "budget": 35000,
        "transportation": 7000,
        "accommodation": 8000,
        "food": 6000,
        "shopping": 10000,
        "activities": 5000
    },
    {
        "employee_id": "E007",
        "employee_name": "Nikitha",
        "budget": 40000,
        "transportation": 12000,
        "accommodation": 10000,
        "food": 8000,
        "shopping": 9000,
        "activities": 7000
    },
    {
        "employee_id": "E008",
        "employee_name": "Danalaxmi",
        "budget": 25000,
        "transportation": 5000,
        "accommodation": 7000,
        "food": 4000,
        "shopping": 6000,
        "activities": 5000
    }
]

categories = [
    "transportation",
    "accommodation",
    "food",
    "shopping",
    "activities"
]

category_names = [
    "Transportation",
    "Accommodation",
    "Food",
    "Shopping",
    "Activities"
]

total_group_expenses = 0
category_totals = [0, 0, 0, 0, 0]

highest_expense = 0
lowest_expense = 0

highest_employees = []
lowest_employees = []

print("\n EMPLOYEE EXPENSES")

# Calculate employee expenses

for employee in employees:

    total = 0
    for category in categories:
        total = total + employee[category]
    employee["total_expenses"] = total
    employee["remaining_budget"] = employee["budget"] - total
    employee["utilization"] = (total / employee["budget"]) * 100
    total_group_expenses = total_group_expenses + total
    for i in range(len(categories)):                                   # Calculate category-wise group expenses
        category_totals[i] = category_totals[i] + employee[categories[i]]

    if employee["utilization"] < 50:                                # Spending status
        employee["status"] = "Low Spending"

    elif employee["utilization"] < 80:
        employee["status"] = "Normal Spending"

    elif employee["utilization"] <= 100:
        employee["status"] = "High Spending"

    else:
        employee["status"] = "Budget Exceeded"
average_expenses = total_group_expenses / len(employees)                # Calculate group average
print("\n GROUP SUMMARY ")
print("Total Group Expenditure:", total_group_expenses)
print("Average Expenditure:", round(average_expenses, 2))
highest_expense = employees[0]["total_expenses"]                        #Highest and lowest spending employees
lowest_expense = employees[0]["total_expenses"]
for employee in employees:

    if employee["total_expenses"] > highest_expense:
        highest_expense = employee["total_expenses"]

    if employee["total_expenses"] < lowest_expense:
        lowest_expense = employee["total_expenses"]
print("\nHighest Spending Employees:")
for employee in employees:
    if employee["total_expenses"] == highest_expense:
        print(employee["employee_name"], "-", highest_expense)
print("\nLowest Spending Employees:")
for employee in employees:
    if employee["total_expenses"] == lowest_expense:
        print(employee["employee_name"], "-", lowest_expense)
print("\nBUDGET ALERTS ")                                                         # Budget alerts
for employee in employees:
    if employee["total_expenses"] > employee["budget"]:
        print(employee["employee_name"], "- Budget Exceeded")

    elif employee["remaining_budget"] < employee["budget"] * 0.10:
        print(employee["employee_name"], "- Less than 10% Budget Remaining")

    else:
        print(employee["employee_name"], "- Budget Safe")
print("\nABOVE AVERAGE SPENDING")                                                     # Employees spending above group average
for employee in employees:
    if employee["total_expenses"] > average_expenses:
        print(employee["employee_name"], "-", employee["total_expenses"])
print("\nSHOPPING SPENDING ALERT ")                                                   # Employees spending more than 40% on shopping
found = False
for employee in employees:
    shopping_percentage = (employee["shopping"] / employee["budget"]) * 100
    if shopping_percentage > 40:
        print(employee["employee_name"], "-", round(shopping_percentage, 2), "%")
        found = True
if found == False:
    print("No employees spending more than 40% on shopping")   
print("\nCATEGORY-WISE HIGHEST SPENDING")                                               #Highest spending in each category
for i in range(len(categories)):
    highest_category_expense = 0
    for employee in employees:        
        if employee[categories[i]] > highest_category_expense:
            highest_category_expense = employee[categories[i]]
    print("\n", category_names[i], ":", highest_category_expense)
    for employee in employees:
        if employee[categories[i]] == highest_category_expense:
            print("Employee:", employee["employee_name"])
print("\nSHOPPING VS FOOD AND TRANSPORTATION ")    
found = False                          # Shopping greater than food + transportation
for employee in employees:
    combined_expenses = employee["food"] + employee["transportation"]
    if employee["shopping"] > combined_expenses:
        print(employee["employee_name"])
        found = True 
if found == False:
    print("No employees satisfy this condition")       
print("\nHIGHEST GROUP EXPENSE CATEGORY")                                      # Category with highest group expenditure
highest_category_total = category_totals[0]
for i in range(len(category_totals)):
    if category_totals[i] > highest_category_total:
        highest_category_total = category_totals[i]
for i in range(len(category_totals)):

    if category_totals[i] == highest_category_total:
        print(category_names[i], "-", highest_category_total)
print("\nEMPLOYEE EXPENSE RANKING ")                                              #Rank employees by total expenses
for i in range(len(employees)):
    for j in range(0, len(employees) - i - 1):
        if employees[j]["total_expenses"] < employees[j + 1]["total_expenses"]:
            temp = employees[j]
            employees[j] = employees[j + 1]
            employees[j + 1] = temp
rank = 1
for employee in employees:
    print( rank,employee["employee_name"],"-",employee["total_expenses"])
    rank = rank + 1
print("\n COMPLETE EMPLOYEE EXPENSE REPORTS")                                          # Complete employee expense reports
for employee in employees:
    print("Employee ID:", employee["employee_id"])
    print("Employee Name:", employee["employee_name"])
    print("\nCategory-wise Expenses:")
    for i in range(len(categories)):
        print(category_names[i], ":", employee[categories[i]])
    print("\nTotal Expenses:", employee["total_expenses"])
    print("Allocated Budget:", employee["budget"])
    print("Remaining Budget:", employee["remaining_budget"])
    print("Budget Utilization:", round(employee["utilization"], 2), "%")
    print("Spending Status:", employee["status"]) 
           
