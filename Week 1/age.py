# program 10 Calculate your age in days.

birth_year = int(input("Enter your birth year: "))
current_year = 2026  
age_years = current_year - birth_year
age_days = age_years * 365  
print("Your age:",age_years," years")
print("Your age in days: ",age_days)