donations = []


def add_donation(amount):
    if amount <= 0:
        return "Invalid donation amount"
    donations.append(amount)
    return "Donation recorded successfully"


def view_donations():
    if not donations:
        return "No donations found"
    return donations


def main():
    while True:
        print("\nCharity Donation Tracker")
        print("1. Add Donation")
        print("2. View Donations")
        print("3. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            try:
                amount = float(input("Enter donation amount: £"))
                print(add_donation(amount))
            except ValueError:
                print("Invalid donation amount")

        elif choice == "2":
            print(view_donations())

        elif choice == "3":
            print("Goodbye")
            break

        else:
            print("Invalid option")


if __name__ == "__main__":
    main()