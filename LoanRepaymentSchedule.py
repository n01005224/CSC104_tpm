"""CSC104 Project 2: Loan Repayment Schedule."""

# START
# REPEAT
#  Display menu and read choice
#  IF choice is 3: say goodbye and STOP
#  ELSE IF choice is 1 or 2:
#    Read amount; WHILE under 0.01 after rounding, explain and reread
#    Read rate; WHILE not positive, explain and reread
#    Read years; WHILE not positive and whole, explain and reread
#    IF choice is 1: calculate payment and display it
#    ELSE: build schedule
#      IF schedule is empty: explain the problem
#      ELSE: display rows and totals
#        Ask whether to save
#        IF yes: read filename and try to create a new file
#         IF it succeeds: confirm
#          ELSE: explain and leave any existing file unchanged
#  ELSE: explain unknown choice
#  Return to menu

def get_menu_choice():
    """Display the menu and return the raw choice as a str."""
    print("\nLoan Application")
    print("1. Calculate monthly payment")
    print("2. Display loan schedule")
    print("3. Quit")
    return input("Enter your choice: ")


def get_positive_number(prompt):
    """Prompt until the entry is positive; return it as a float."""
    value = float(input(prompt))
    while value <= 0:
        print("Please enter a number greater than 0.")
        value = float(input(prompt))
    return value


def get_loan_amount():
    """Prompt until the amount is at least $0.01 after rounding; return it."""
    amount = round(get_positive_number("Loan amount: "), 2)
    while amount < 0.01:
        print("The amount must be at least $0.01.")
        amount = round(get_positive_number("Loan amount: "), 2)
    return amount


def get_valid_years():
    """Prompt until the entry is a positive whole number; return an int."""
    years = get_positive_number("Years: ")
    while not years.is_integer():
        print("Years must be a whole number.")
        years = get_positive_number("Years: ")
    return int(years)


def monthly_loan_payment(amount, rate, years):
    """Return the unrounded monthly payment.

    Require positive amount and annual percentage rate, and positive int years.
    """
    monthly_rate = rate / 100 / 12
    periods = years * 12
    return amount * monthly_rate / (1 - (1 + monthly_rate) ** -periods)


def build_schedule(amount, annual_rate_percent, years):
    """Return a list of row dictionaries using cent rounding.

    Require amount >= 0.01, a positive rate and positive int years.
    Return [] if the rounded payment cannot reduce the principal.
    """
    balance = round(amount, 2)
    monthly_rate = annual_rate_percent / 100 / 12
    periods = years * 12
    payment = round(
        monthly_loan_payment(balance, annual_rate_percent, years), 2)

    if payment <= round(balance * monthly_rate, 2):
        return []

    rows = []
    number = 1
    while number <= periods and balance > 0:
        interest = round(balance * monthly_rate, 2)
        amount_owed = round(balance + interest, 2)
        if number == periods or payment >= amount_owed:
            actual_payment = amount_owed
        else:
            actual_payment = payment
        principal = round(actual_payment - interest, 2)
        ending = round(balance - principal, 2)

        row = {"number": number, "beginning": balance,
               "payment": actual_payment, "interest": interest,
               "principal": principal, "ending": ending}
        rows.append(row)

        balance = ending
        number += 1
    return rows


def format_schedule_row(row):
    """Return one aligned str for a row with six numeric fields."""
    return (f"{row['number']:>4}"
            f"{row['beginning']:>12,.2f}"
            f"{row['payment']:>12,.2f}"
            f"{row['interest']:>12,.2f}"
            f"{row['principal']:>12,.2f}"
            f"{row['ending']:>12,.2f}")


def format_headings():
    """Return the schedule's column headings as one aligned str."""
    return (f"{'No.':>4}{'Beginning':>12}{'Payment':>12}"
            f"{'Interest':>12}{'Principal':>12}{'Ending':>12}")


def display_schedule(rows):
    """Print headings, every row and totals. Require a nonempty list."""
    print(format_headings())
    total_paid = 0
    total_interest = 0
    for row in rows:
        print(format_schedule_row(row))
        total_paid = round(total_paid + row["payment"], 2)
        total_interest = round(total_interest + row["interest"], 2)
    print(f"Total paid:     ${total_paid:,.2f}")
    print(f"Total interest: ${total_interest:,.2f}")


def save_schedule(rows, filename):
    """Write valid nonempty rows to a new UTF-8 text file.

    Return True on success. If the file exists, explain
    and return False without overwriting it.
    """
    try:
        with open(filename, "x", encoding="utf-8") as file:
            file.write(format_headings() + "\n")
            for row in rows:
                file.write(format_schedule_row(row) + "\n")
    except FileExistsError:
        print(f"{filename} already exists. It was not changed.")
        return False
    except OSError:
        print("The file could not be saved. Check the filename.")
        return False
    return True


def main():
    """Run the menu until the user quits."""
    choice = get_menu_choice()
    while choice != "3":
        if choice == "1" or choice == "2":
            amount = get_loan_amount()
            rate = get_positive_number("Annual interest rate (%): ")
            years = get_valid_years()
            if choice == "1":
                payment = monthly_loan_payment(amount, rate, years)
                print(f"Monthly payment: ${payment:,.2f}")
            else:
                rows = build_schedule(amount, rate, years)
                if rows:
                    display_schedule(rows)
                    answer = input("Save schedule to a file? (y/n): ")
                    if answer.strip().lower() == "y":
                        filename = input("Filename: ").strip()
                        if save_schedule(rows, filename):
                            print(f"Saved to {filename}.")
                else:
                    print("No schedule: the rounded payment does not "
                          "reduce the principal.")
        else:
            print("Unknown choice. Enter 1, 2, or 3.")
        choice = get_menu_choice()
    print("Goodbye!")


if __name__ == "__main__":
    main()
