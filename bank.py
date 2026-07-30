class BankSystem:
    def __init__(self):
       
        self.transactions = [
            {"account": "ACC001", "type": "Deposit", "amount": 5000},
            {"account": "ACC002", "type": "Withdrawal", "amount": 12000},
            {"account": "ACC001", "type": "Withdrawal", "amount": 2000},
            {"account": "ACC003", "type": "Deposit", "amount": 15000},
            {"account": "ACC002", "type": "Deposit", "amount": 4000},
        ]

    def process_transactions(self):
        total_deposits = 0
        total_withdrawals = 0
        balances = {}
        suspicious_withdrawals = []

        for tx in self.transactions:
            acc = tx["account"]
            amount = tx["amount"]
            tx_type = tx["type"]

            if acc not in balances:
                balances[acc] = 0

            if tx_type == "Deposit":
                total_deposits += amount
                balances[acc] += amount
            elif tx_type == "Withdrawal":
                total_withdrawals += amount
                balances[acc] -= amount
                if amount > 10000:
                    suspicious_withdrawals.append((acc, amount))

       
        print(f"--- Bank Report ---")
        print(f"Total Deposits: ${total_deposits}")
        print(f"Total Withdrawals: ${total_withdrawals}")
        
        print("\nFinal Balances:")
        for acc, bal in balances.items():
            print(f"Account {acc}: ${bal}")

        if balances:
            highest_bal_acc = max(balances, key=balances.get)
            print(f"\nHighest Balance Account: {highest_bal_acc} (${balances[highest_bal_acc]})")

        print("\nSuspicious Withdrawals (> $10,000):")
        if suspicious_withdrawals:
            for acc, amt in suspicious_withdrawals:
                print(f"Alert! Account {acc} withdrew ${amt}")
        else:
            print("None")

if __name__ == "__main__":
    bank = BankSystem()
    bank.process_transactions()
