def get_menu_choice():
    """Display the menu and return the raw choice as a str."""
    print("\nLoan Application")
    print("1. Calculate monthly payment")
    print("2. Display loan schedule")
    print("3. Quit")
    return input("Choose an option: ")


def get_positive_number(prompt):
    """Prompt until a positive number is entered; return it as a float."""
    while True:
        value = float(input(prompt))
        if value > 0:
            return value
        print("Please enter a number greater than 0.")


def get_valid_years():
    """Prompt until positive whole years are entered; return an int."""
    while True:
        years = float(input("Years: "))
        if years > 0 and years == int(years):
            return int(years)
        print("Years must be a positive whole number.")


def monthly_loan_payment(amount, rate, years):
    """Return the unrounded monthly payment. No input or output.

    amount, rate (percent) must be positive; years a positive int.
    """
    monthly_rate = rate / 100 / 12
    periods = years * 12
    return amount * monthly_rate / (1 - (1 + monthly_rate) ** -periods)


def build_schedule(amount, annual_rate_percent, years):
    """Return a list of row dictionaries for the repayment schedule.

    Requires amount >= 0.01 (after cent rounding), a positive rate, and a
    positive integer years. Each row has keys: number, beginning, payment,
    interest, principal, ending. Returns [] if the rounded payment cannot
    reduce principal. No input, printing, or files.
    """
    amount = round(amount, 2)
    monthly_rate = annual_rate_percent / 100 / 12
    periods = years * 12
    regular = round(monthly_loan_payment(amount, annual_rate_percent, years), 2)

    if regular <= round(amount * monthly_rate, 2):
        return []

    rows = []
    number = 1
    balance = amount
    while number <= periods and balance > 0:
        interest = round(balance * monthly_rate, 2)
        amount_owed = round(balance + interest, 2)
        if number == periods or regular >= amount_owed:
            payment = amount_owed
        else:
            payment = regular
        principal = round(payment - interest, 2)
        ending = round(balance - principal, 2) + 0.0  # avoid -0.0
        row = {"number": number, "beginning": balance, "payment": payment,
               "interest": interest, "principal": principal, "ending": ending}
        rows.append(row)
        balance = ending
        number += 1
    return rows


def format_schedule_row(row):
    """Return one aligned string for a schedule row (number width 4, each
    money value width 12 with commas and 2 decimals). Does not print."""
    return (f"{row['number']:>4}"
            f"{row['beginning']:>12,.2f}"
            f"{row['payment']:>12,.2f}"
            f"{row['interest']:>12,.2f}"
            f"{row['principal']:>12,.2f}"
            f"{row['ending']:>12,.2f}")


def display_schedule(rows):
    """Print headings, all rows, total paid and total interest.

    rows must be a nonempty list from build_schedule. Returns None and
    does not modify rows.
    """
    print(f"{'No.':>4}{'Beginning':>12}{'Payment':>12}"
          f"{'Interest':>12}{'Principal':>12}{'Ending':>12}")
    total_paid = 0.0
    total_interest = 0.0
    for row in rows:
        print(format_schedule_row(row))
        total_paid += row["payment"]
        total_interest += row["interest"]
    print(f"\nTotal paid:     ${total_paid:,.2f}")
    print(f"Total interest: ${total_interest:,.2f}")


def get_loan_inputs():
    amount = round(get_positive_number("Loan amount: $"), 2)
    while amount < 0.01:
        print("Amount must be at least $0.01 after rounding.")
        amount = round(get_positive_number("Loan amount: $"), 2)
    rate = get_positive_number("Annual interest rate (6 for 6%): ")
    years = get_valid_years()
    return amount, rate, years


def main():
    while True:
        choice = get_menu_choice().strip()
        if choice == "1":
            amount, rate, years = get_loan_inputs()
            payment = round(monthly_loan_payment(amount, rate, years), 2)
            print(f"Monthly payment: ${payment:,.2f}")
        elif choice == "2":
            amount, rate, years = get_loan_inputs()
            rows = build_schedule(amount, rate, years)
            if not rows:
                print("The payment is too small to reduce the loan balance.")
            else:
                display_schedule(rows)
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Unknown choice. Please enter 1, 2, or 3.")


main()
