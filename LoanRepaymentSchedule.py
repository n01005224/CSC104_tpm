def build_schedule(amount, annual_rate_percent, years):
    """Build a monthly repayment schedule.

    Require amount >= 0.01, positive annual_rate_percent, positive int years.
    Return a list of row dictionaries (number, beginning, payment, interest,
    principal, ending) using cent rounding. Return [] if the rounded regular
    payment cannot reduce principal. No input, printing, or files.
    """
    amount = round(amount, 2)
    if amount < 0.01 or annual_rate_percent <= 0 or years <= 0:
        raise ValueError("invalid loan values")

    payment = round(monthly_loan_payment(amount, annual_rate_percent, years), 2)
    monthly_rate = annual_rate_percent / 100 / 12
    periods = years * 12

    if payment <= round(amount * monthly_rate, 2):
        return []

    rows = []
    number = 1
    balance = amount
    while number <= periods and balance > 0:
        beginning = balance
        interest = round(beginning * monthly_rate, 2)
        amount_owed = round(beginning + interest, 2)

        if number == periods or payment >= amount_owed:
            actual_payment = amount_owed
        else:
            actual_payment = payment

        principal = round(actual_payment - interest, 2)
        ending = round(beginning - principal, 2)

        row = {"number": number, "beginning": beginning,
               "payment": actual_payment, "interest": interest,
               "principal": principal, "ending": ending}
        rows.append(row)

        balance = ending
        number += 1
    return rows


def format_schedule_row(row):
    """Return one aligned string for a schedule row (number width 4;
    five money values, each width 12 with commas and 2 decimals).
    Require the six numeric row fields. Do not print."""
    return (f"{row['number']:>4}"
            f"{row['beginning']:>12,.2f}"
            f"{row['payment']:>12,.2f}"
            f"{row['interest']:>12,.2f}"
            f"{row['principal']:>12,.2f}"
            f"{row['ending']:>12,.2f}")


def display_schedule(rows):
    """Print headings, every row, total paid, and total interest.
    Require a nonempty list from build_schedule. Return None;
    do not change rows."""
    print(f"{'No.':>4}{'Beginning':>12}{'Payment':>12}"
          f"{'Interest':>12}{'Principal':>12}{'Ending':>12}")
    total_paid = 0
    total_interest = 0
    for row in rows:
        print(format_schedule_row(row))
        total_paid += row["payment"]
        total_interest += row["interest"]
    print(f"Total paid:     ${total_paid:,.2f}")
    print(f"Total interest: ${total_interest:,.2f}")
