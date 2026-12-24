def get_number(prompt, number_type=float, minimum=0):
    while True:
        try:
            value = number_type(input(prompt))
            if value < minimum:
                print(f"Please enter a value of at least {minimum}.")
                continue
            return value
        except ValueError:
            print("That's not a valid number. Try again.")


def main():
    print("=== Tip & Bill Splitter ===\n")

    bill = get_number("Enter the bill amount: ", float, minimum=0)
    tip_percent = get_number("Tip percentage (e.g. 10, 15, 20): ", float, minimum=0)
    people = get_number("Number of people: ", int, minimum=1)

    tip_amount = bill * tip_percent / 100
    total = bill + tip_amount
    per_person = total / people

    print("\n--- Summary ---")
    print(f"Bill:             {bill:.2f}")
    print(f"Tip ({tip_percent:g}%):        {tip_amount:.2f}")
    print(f"Total:            {total:.2f}")
    print(f"Each person pays: {per_person:.2f}")


if __name__ == "__main__":
    main()