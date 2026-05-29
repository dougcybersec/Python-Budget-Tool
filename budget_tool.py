import sys

GREEN = "\033[32m"
RED = "\033[31m"
RESET = "\033[0m"

def main():
    percent_saved = .25
    weeks = 52
    months = 12
    salary = get_salary()
    taxed_income = apply_tax(salary)
    after_expenses = subtract_expenses(taxed_income)
    weekly_income = after_expenses / weeks
    monthly_income = after_expenses / months
    monthly_saved = percent_saved * monthly_income
    yearly_saved = percent_saved * after_expenses
    print()
    print(f"Your annual income after taxes, expenses, and without deductions is: {GREEN}${after_expenses:,.2f}{RESET}")
    print()
    print(f"Your weekly income equals out to {GREEN}${weekly_income:,.2f}{RESET} and your monthly income equals {GREEN}${monthly_income:,.2f}{RESET}")
    print()
    print(f"Saving 25% of your monthly income would equal {GREEN}${monthly_saved:,.2f}{RESET}")
    print()
    print(f"Saving 25% of your annual income would equal {GREEN}${yearly_saved:,.2f}{RESET}")
    print()
    go_again()

def get_salary():
    weekly = 40
    yearly = 52
    salary = 0.0
    total_hourly = 0.0

    print()
    print("***Budget Tool***")
    print()

    while salary == 0.0 and total_hourly == 0.0:
        try:
            hr_or_sal = int(input("Enter One for Hourly, Two for salary: "))
            if hr_or_sal == 1:
                hourly_rate = float(input("Enter your hourly rate: "))
                full_part_time = float(input("Enter 1 for full time, and 2 for part time: "))

                if full_part_time == 1:
                    total_hourly = hourly_rate * weekly * yearly
                    print(f"Annual Income: {GREEN}${total_hourly:,.2f}{RESET}")
                    return total_hourly

                elif full_part_time == 2:
                    hours_worked = float(input("How many hours are you working per week?: "))
                    total_hourly = hours_worked * hourly_rate * yearly
                    print()
                    print(f"Annual Income for {hours_worked} hours per week is {GREEN}{total_hourly:,.2f}{RESET}")
                    return total_hourly

                else:
                    print("Invalid input. Please input 1 or 2.") 
            
            elif hr_or_sal == 2:
                salary = float(input("How much money per year do you make?: "))
                return salary
            else:
                print("Invalid input. Please input 1 or 2.")
        except ValueError:
            print("Input must be a 1 or 2.")

def apply_tax(salary):
    state_tax = .0575
    social_security = 0.062
    tax = 0.00

    tax_dict = {
        0:.10,
        11000:.12,
        44725:.22,
        95375:.24,
        182100:.32,
        231250:.34,
        578125:.37
    }


    previous_bracket = 0
    sorted_brackets = sorted(tax_dict.keys())

    for bracket in sorted_brackets:
        if salary > bracket:
            taxable_amount = min(salary - previous_bracket, bracket - previous_bracket)
            tax += taxable_amount * tax_dict[previous_bracket]
            previous_bracket = bracket
        else:
            tax += (salary - previous_bracket) * tax_dict[previous_bracket]
            break
    
    state_income_tax = salary * state_tax
    social_security_tax = salary * social_security
    total_tax = tax + social_security_tax + state_income_tax
    new_salary = salary - total_tax

    print()
    print(f'Federal Income Tax: {RED}-${tax:,.2f}{RESET}')
    print(f'Georgia State Income Tax: {RED}-${state_income_tax:,.2f}{RESET}')
    print(f'Social Security (FICA) {RED}-${social_security_tax:,.2f}{RESET}')
    print(f'Total Taxes: {RED}-${total_tax:,.2f}{RESET}' )
    print(f'Income After Taxes: {GREEN}${new_salary:,.2f}{RESET}')
    print()
    return new_salary

def subtract_expenses(taxed_income):
    year = 12
    new_expense = 0
    again = 'y'
    while again.lower() == 'y':
        while True:
            try:
                expenses = float(input(f"Enter a monthly expense:"))
                break

            except ValueError:
                print("Please enter a valid number.")

        new_expense += expenses
        print(f"This expense per year equals: {RED}-${year * new_expense:,.2f}{RESET}")
        print()
        again = input("Do you have another expense? y/n: ")
    yearly_expenses = new_expense * year
    after_expenses = taxed_income - yearly_expenses
    return after_expenses

def go_again():
    while True:
        again = input("Enter y to go again: ").lower()
        if again == 'y':
            return main()
        else:
            print("Exiting...")
            sys.exit()

if __name__ == "__main__":
    main()