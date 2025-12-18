
from bank_account import BankAccount

def main():
    
    account = BankAccount(initial_balance=0, interest_rate=0.05)

    account.deposit(1000)
    account.withtdraw(500)
    account.calculate_interest()

    print("Balance final (POO)", account.balance)

if _name_=="_main_":
    main()