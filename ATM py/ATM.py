import csv

# Accounts and functions related to database, arnel love elizabeth hahahahaha
def load_accounts(filename="accounts.csv"):
    accounts = {}
    with open(filename, mode="r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            accounts[row["pin"]] = float(row["balance"])
    return accounts

def save_accounts(accounts, filename="accounts.csv"):
    with open(filename, mode="w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["pin", "balance"])  # header
        for pin, balance in accounts.items():
            writer.writerow([pin, balance])

accounts = load_accounts()

# Functions 

def bal_check(accounts, pin):
    print("Your balance is: ", accounts[pin])

def depo(accounts, pin, amount):
    accounts[pin] += amount
    print(f"Deposited {amount}. New balance: {accounts[pin]}")
    save_accounts(accounts)

def withdr(accounts, pin, amount):
    if accounts[pin] >= amount:
        accounts[pin] -= amount
        print(f"Withdrew {amount}. New balance: {accounts[pin]}")
        save_accounts(accounts)
    else:
        print("Balance insufficient")

# PIN authentication
attempts = 5
pin = None

while attempts > 0:
    pin_try = input("Enter your 4- or 6-digit PIN: ")
    if pin_try in accounts:
        print("PIN Authenticated  ")
        pin = pin_try
        break
    else:
        print("Invalid PIN. Try again.")
        attempts -= 1

if not pin:
    print("Too many attempts. Account locked  ")
else:
    # Main transaction loopers
    another = "yes"
    while another.lower() == "yes":
        choice = input("\nChoose: balance / deposit / withdraw / arnelalbesa / exit\n> ").lower()

        if choice == "balance":
            bal_check(accounts, pin)

        elif choice == "deposit":
            amount_input = input("Enter amount (or type 'exit' to cancel): ")
            if amount_input.lower() != "exit":
                try:
                    amount = float(amount_input)
                    depo(accounts, pin, amount)
                except ValueError:
                    print("Invalid amount. Numbers only.")

        elif choice == "withdraw":
            amount_input = input("Enter amount (or type 'exit' to cancel): ")
            if amount_input.lower() != "exit":
                try:
                    amount = float(amount_input)
                    withdr(accounts, pin, amount)
                except ValueError:
                    print("Invalid amount. DIGITZ only.")
        elif choice == "arnelalbesa":
            print("Arnel Albesa love Elizabeth")
            break

        elif choice == "exit":
            print("Thank you. Goodbye ")
            break

        else:
            print("Invalid choice. Try again.")

        # ARNEL ALBESA JR. B)
        if choice != "exit":  # only ask if they didn’t already quit
            another = input("\nDo you want another transaction? (yes/no): ")
            if another.lower() != "yes":
                print("Thank you. Goodbye ")
                break
