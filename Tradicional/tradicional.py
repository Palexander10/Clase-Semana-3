#EJEMPLO TRADICION
#SOLO UN ARCHIVO
#VARIABLES GLOBALES

balace = 0
interest_rate = 0.05 #5%

def deposit(amount):
    global balace
    balace += amount

def withdraw(amount):
    global balace
    if amount <= balace:
        balace -= amount
    else:
        print("Fondos insuficientes")

def calculate_interest():
    global balace, interest_rate
    balace += balace * interest_rate


def main():
    deposit(1000)
    withdraw(500)
    calculate_interest()
    print("Balance final (tradicional)",balace)

if __name__=="_main_":
    main()

