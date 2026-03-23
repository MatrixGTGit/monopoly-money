class MonopolyMoney:
    def __init__(self):
        # Standard verdier i Monopol
        self.notes = {
            1: 0,
            5: 0,
            10: 0,
            20: 0,
            50: 0,
            100: 0,
            500: 0
        }

    def add(self, value, amount=1):
        if value in self.notes:
            self.notes[value] += amount
        else:
            raise ValueError("Ugyldig seddelverdi i Monopol.")

    def total(self):
        return sum(value * amount for value, amount in self.notes.items())

    def __str__(self):
        return "\n".join([f"{value}$: {amount} stk" for value, amount in self.notes.items()])


# Eksempelbruk
bank = MonopolyMoney()

bank.add(500, 2)   # Legg til to 500-lapper
bank.add(100, 5)   # Legg til fem 100-lapper
bank.add(20, 3)    # Legg til tre 20-lapper

print("Dine Monopol-penger:")
print(bank)
print("Total:", bank.total(), "$")

