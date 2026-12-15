# ======================================================================
# loan_menu.py
# Loan Calculator: a repeating menu that uses while and for loops.
# ======================================================================
#
# PLAN (where the menu repeats, how a choice selects an action, how it stops)
#   START
#   LOOP (while choice != "3"):
#       DISPLAY menu
#       READ choice as text
#       IF choice == "1":
#           READ amount   -> repeat until amount > 0
#           READ rate     -> repeat until rate > 0
#           READ years    -> repeat until years > 0 and whole
#           CONVERT years to int, CALL monthly_loan_payment, DISPLAY result
#       ELIF choice == "2":
#           READ years    -> repeat until years > 0 and whole
#           number_of_payments = years * 12
#           FOR payment_number from 1 to number_of_payments: DISPLAY label
#       ELIF choice == "3":
#           DISPLAY goodbye (loop condition now ends the program)
#       ELSE:
#           EXPLAIN the choice is unknown (menu is shown again)
#       (after any branch, control returns to the top of the loop)
#   END
#
#   Retry path for invalid input: each prompt sits in its own while loop.
#   An invalid value prints a message and loops back to the same prompt.
#   A valid value ends that inner loop and the program moves on.
#
# AI USE: I used Claude to help draft this program
#   "I wrote the function descriptions first, then prompted
#   Copilot for the validation loops. I changed it to keep years as a
#   float until validation passed." 
#
# EXPLANATIONS
#   Why while for the menu? We do not know in advance how many actions the
#   user will want. while repeats until a condition (choice is "3") is met.
#   Why for for payment labels? We know exactly how many labels to print
#   (years * 12), so a counted for loop over range() fits.
#   Why is the range() stop one greater than the final payment number?
#   range() excludes its stop value. To include payment 12 the stop must
#   be 13, which is why the code uses number_of_payments + 1.
# ======================================================================


def get_menu_choice():
    """Display the menu and return the raw choice as a str."""
    print("\nLoan Calculator")
    print("1. Calculate a monthly loan payment")
    print("2. Display payment numbers for a loan term")
    print("3. Quit")
    return input("Enter your choice: ")


def get_positive_number(prompt):
    """Prompt until the user enters a number > 0; return it as a float."""
    value = float(input(prompt))
    while value <= 0:
        print("The value must be greater than zero. Try again.")
        value = float(input(prompt))
    return value


def get_valid_years():
    """Prompt until years is positive and whole-valued; return an int."""
    years = float(input("Number of years: "))   # keep as float while checking
    while years <= 0 or years != int(years):
        print("Years must be a positive whole number. Try again.")
        years = float(input("Number of years: "))
    return int(years)                            # convert only after validation


def monthly_loan_payment(amount, rate, years):
    """Return the unrounded monthly payment. No input or output.

    Require positive amount and rate (rate is a percent, 6 means 6%)
    and a positive integer number of years.
    """
    monthly_rate = rate / 100 / 12
    periods = years * 12
    return amount * monthly_rate / (1 - (1 + monthly_rate) ** -periods)


def main():
    """Run the repeating menu. Return None."""
    choice = get_menu_choice()
    while choice != "3":
        if choice == "1":
            amount = get_positive_number("Loan amount: ")
            rate = get_positive_number("Annual interest rate (%): ")
            years = get_valid_years()
            payment = monthly_loan_payment(amount, rate, years)
            print(f"Monthly payment: ${payment:,.2f}")
        elif choice == "2":
            years = get_valid_years()
            number_of_payments = years * 12
            for payment_number in range(1, number_of_payments + 1):
                print(f"Payment {payment_number}")
        else:
            print("Unknown choice. Please enter 1, 2, or 3.")
        choice = get_menu_choice()
    print("Goodbye!")


main()

    else:
        print(f"'{choice}' is not a valid choice. Please enter 1, 2, or 3.")
