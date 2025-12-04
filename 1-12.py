categories = ["Food", "Transport", "Rent","Entertainment"]
expenses = [500, 150, 1000, 200]

max_expense = max(expenses)

max_index = expenses.index(max_expense)

most_expensive_category = categories[max_index]

print(f"Najdroższa kategoria to: {most_expensive_category}")
print(f"Koszt: {max_expense}")