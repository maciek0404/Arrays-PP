def weekday(n):
    weekdays = ["Monday", "Tuesday", "Wednesday",
         "Thursday", "Friday", "Saturday", "Sunday"]
    
    return weekdays[n - 1]

n = int(input("Enter day number: "))
print(f"It is: {weekday(n)} ")