
# ==========================================
#       PERSONAL FINANCE CALCULATOR
# ==========================================

print('='*50)
print('Personal Finance Calculator')
print('='*50)

print("\n--- PERSONAL & INCOME DETAILS ---")

full_name = input('enter your full name:')
monthly_salary = eval(input('enter your monthly salary:'))
annual_bonus = eval(input('enter your annual bonus:'))
monthly_side_income = eval(input('enter your monthly side income:'))

print("\n--- MONTHLY EXPENSE DETAILS ---")

monthly_rent = eval(input('enter monthly rent:'))
monthly_food = eval(input('enter monthly food budget:'))
monthly_transport = eval(input('enter monthly transport cost:'))
monthly_utilities = eval(input('enter monthly utilities:'))
monthly_entertainment = eval(input('enter monthly entertainment budget:'))

print("\n--- SAVINGS GOAL DETAILS ---")

current_saving = eval(input('enter current savings: '))
target_saving = eval(input('enter target savings: '))
noOfMonth = eval(input('enter the no of months to reach the goal:'))


# --------------------------------------
# PROCESSING
# --------------------------------------

# total monthly bonus
monthly_bonus = annual_bonus / 12

# total monthly income
total_monthly_income = monthly_salary + monthly_bonus + monthly_side_income

# total monthly expenses
monthly_expense = monthly_rent + monthly_food + monthly_transport + monthly_utilities + monthly_entertainment

#monthly saving
monthly_saving = total_monthly_income - monthly_expense

#total annual income
annual_income = total_monthly_income * 12

# annual expense
annual_expense = monthly_expense * 12

# annual saving
annual_saving = monthly_saving * 12


#percentage

rent_percentage = (monthly_rent/monthly_expense)*100
food_percentage = (monthly_food/monthly_expense)*100
saving_percentage = (monthly_saving/monthly_expense)*100
food_percentage = (monthly_food/monthly_expense)*100

# expense ratio
expense_ratio = (monthly_expense/total_monthly_income)*100

# saving gap
saving_gap = target_saving - current_saving

# required monthly savings
required_monthly_savings = saving_gap / noOfMonth

#estimated months to reach goal
estimated_months = saving_gap / required_monthly_savings

#weekly income
weekly_income = annual_income/52;

#weekly expense
weekly_expense = annual_expense/52;

# daily income
daily_income = annual_income/365

#daily expense
daily_expense = annual_expense/365


# --------------------------------------
# OUTPUT
# --------------------------------------

print('='*50)
print('FINANCIAL SUMMARY')
print('='*50)

# --------------------------------------
# INCOME BREAKDOWN
# --------------------------------------

print('---INCOME BREAKDOWN---')

print('Salary : ', monthly_salary)
print('Monthly Bonus : ', monthly_bonus)
print('Side Income : ', monthly_side_income)
print('Total Income : ', total_monthly_income)

# --------------------------------------
# EXPENSE BREAKDOWN
# --------------------------------------

print("\n--- EXPENSE BREAKDOWN ---")

print('Rent : ', monthly_rent)
print('Food : ', monthly_food)
print('Transport : ', monthly_transport)
print('Utilities : ', monthly_utilities)
print('Entertainment : ', monthly_entertainment)
print('Total Expenses : ', monthly_expense)

# --------------------------------------
# SAVINGS & ANALYSIS
# --------------------------------------

print("\n--- SAVINGS & ANALYSIS ---")

print('Monthly Savings : ', monthly_saving)
print('Savings Rate : ', saving_percentage)
print('Expense Ratio : ', expense_ratio)
print('Annual Savings Potential : ', annual_saving)

print('Rent Percentage : ', rent_percentage)
print('Food Percentage : ', food_percentage)

# --------------------------------------
# SAVINGS GOAL PLANNING
# --------------------------------------

print("\n--- SAVINGS GOAL PLANNING ---")

print('Current Savings : ', current_saving)
print('Target Savings : ', target_saving)
print('Savings Gap : ', saving_gap)
print('Desired Time : ', noOfMonth)
print('Need Monthly Saving : ', required_monthly_savings)
print('Estimated Time to Reach Goal : ', estimated_months)

# --------------------------------------
# WEEKLY & DAILY VIEW
# --------------------------------------

print("\n--- WEEKLY & DAILY VIEW ---")

print('Weekly Income : ', weekly_income)
print('Weekly Expenses : ', weekly_expense)
print('Daily Income : ', daily_income)
print('Daily Expenses : ', daily_expense)


# --------------------------------------
# ANNUAL OVERVIEW
# --------------------------------------

print("\n--- ANNUAL OVERVIEW ---")

print('Annual Income : ', annual_income)
print('Annual Expenses : ', annual_expense)
print('Estimated annual savings : ', annual_income)

print('\n' + "=" * 50)
print('END OF FINANCIAL REPORT')
print('=' * 50)
