employees = [
    {
        "employee_id": "E001",
        "employee_name": "suchith",
        "budget": 50000,
        "transportation": 8000,
        "accommodation": 12000,
        "food": 6000,
        "shopping": 5000,
        "activities": 4000
    },
    {
        "employee_id": "E002",
        "employee_name": "Hemanth",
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
        "employee_name": "Charmi",
        "budget": 55000,
        "transportation": 10000,
        "accommodation": 15000,
        "food": 8000,
        "shopping": 7000,
        "activities": 5000
    },
    {
        "employee_id": "E006",
        "employee_name": "Harini",
        "budget": 40000,
        "transportation": 12000,
        "accommodation": 10000,
        "food": 8000,
        "shopping": 9000,
        "activities": 7000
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
for employee in employees:                                        #Calculate employee expenses
    total = 0
    for category in categories:
        total = total + employee[category]
    employee["total_expenses"] = total
    employee["remaining_budget"] = employee["budget"] - total
    employee["utilization"] = (total / employee["budget"]) * 100
    total_group_expenses = total_group_expenses + total
    for i in range(len(categories)):                                      #spending levels
        category_totals[i] = category_totals[i] + employee[categories[i]]
    if employee["utilization"] < 50:
        employee["status"] = "Low Spending"

    elif employee["utilization"] < 80:
        employee["status"] = "Normal Spending"

    elif employee["utilization"] <= 100:
        employee["status"] = "High Spending"

    else:
         employee["status"] = "Budget Exceeded"
    average_expenses = total_group_expenses / len(employees)
print("\nGROUP SUMMARY")                                            #GROUP SUMMARY
print("Total Group Expenditure:", total_group_expenses)
print("Average Expenditure:", round(average_expenses, 2))    

highest_expense = employees[0]["total_expenses"]             #Highest and lowest spending employees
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
for employee in employees:
    if employee["total_expenses"] >employee["budget"]:
        print("\nEmployees Exceeding Budget:")
        print(employee["employee_name"], "-", employee["total_expenses"])
    elif employee["remaining_budget"] < employee["budget"] * 0.10:
        print("\nEmployees with Less than 10% Remaining Budget:")
        print(employee["employee_name"], "-", employee["remaining_budget"])
    else:
        print(employee["employee_name"],"-Budget safe")
for employee in employees:

    if employee["total_expenses"] > average_expenses:
        print(employee["employee_name"], "-", employee["total_expenses"])        
for employee in employees:

    shopping_percentage = (employee["shopping"] / employee["budget"]) * 100

    if shopping_percentage > 40:
        print(employee["employee_name"], "-", round(shopping_percentage, 2), "%")