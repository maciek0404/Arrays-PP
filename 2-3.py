# Weekly expenses for different categories
# [Food, Transport, Utilities]
monthly_expenses = [
   [200, 50, 100],  # Week 1
   [180, 60, 110],  # Week 2
   [220, 55, 105],  # Week 3
   [210, 65, 95]    # Week 4
]

# Calculates expenses
# Use loop statements
sumfood = (monthly_expenses[0][0] + monthly_expenses[1][0] + monthly_expenses[2][0] + monthly_expenses[3][0])
sumtransport = (monthly_expenses[0][1] + monthly_expenses[1][1] + monthly_expenses[2][1] + monthly_expenses[3][1])
sumutilities = (monthly_expenses[0][2] + monthly_expenses[1][2] + monthly_expenses[2][2] + monthly_expenses[3][2])
total = sumfood + sumtransport + sumutilities
sumfirstw = (monthly_expenses[0][0] + monthly_expenses[0][1] + monthly_expenses[0][2])
sumsecondw = (monthly_expenses[1][0] + monthly_expenses[1][1] + monthly_expenses[1][2])
sumthirdw = (monthly_expenses[2][0] + monthly_expenses[2][1] + monthly_expenses[2][2])
sumfourthw = (monthly_expenses[3][0] + monthly_expenses[3][1] + monthly_expenses[3][2])
# Print expenses
print('MONTHLY EXPENSES')
print('----------------')
print('Food:', sumfood)
print('Transport:', sumtransport)
print('Utilities:', sumutilities)
print('Week 1:',sumfirstw)
print('Week 2:',sumsecondw)
print('Week 3:',sumthirdw)
print('Week 4:',sumfourthw)
print('---------------')
print('TOTAL:',total)